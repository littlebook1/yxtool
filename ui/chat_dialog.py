from PyQt5.Qt import *
from ui.generated.chatdlg_ui import Ui_ChatDialog
import sys
import os
from tqdm import tqdm, trange
from PyQt5 import QtCore, QtGui, QtWidgets
from state import skillState, xlsxTagState, filePathState, cleanTagState, cleanEntityEmoji, addNoEntity, addSen, \
    transDlg, skin
from api.xunfei_trans import trans
from api.xunfei_nlu import getCnReply
from core.nlu_mapper import standard_sent
import math
import zipfile
import re
import regex
import copy
import pandas as pd
import time


class Runthread_Chat(QtCore.QThread):
    #  通过类成员对象定义信号对象
    _signal = pyqtSignal(str)

    def __init__(self):
        super(Runthread_Chat, self).__init__()
        self.working = True

    # def __del__(self):
    #     self.working = False
    #     self.wait()

    def run(self):
        transDlg.loadMultDict()
        df_result = pd.DataFrame(
            columns=["原文", "中文译文", "译文映射后句子", "中文回复语", "原语种回复语", "链接","多到中是否读取缓存成功"])
        iData=0
        while iData<len(transDlg.mChatData) and self.working==True:
            print(iData)
            try:
                res = transDlg.multDict[skillState.mLang + '2cn'][transDlg.mChatData[iData]]
                ifMult2Cn = True
            except:
                res = trans(transDlg.mChatData[iData], skillState.mLang, 'cn')
                ifMult2Cn = False
            try:
                lineMapping1 = standard_sent(res, transDlg.mResMappingFirst)
                try:
                    answer=transDlg.multDict['chat'][skillState.mLang][lineMapping1]
                    url='回复语缓存成功'
                except:
                    answer, url = getCnReply(lineMapping1, iData)
                if answer=='数据据识':
                    multiReply='数据据识'
                else:
                    multiReply = trans(answer, 'cn', skillState.mLang)
                df_result.loc[iData] = [transDlg.mChatData[iData],  # 原文
                                      res,  # 中文译文
                                      lineMapping1,  # 译文映射后句子
                                      answer,  # 中文回复语
                                      multiReply,  # 原语种回复语
                                      url,  # 链接
                                      ifMult2Cn]  # 多到中是否读取缓存成功
                self._signal.emit(str(iData) + '\t' + res + '\t' + lineMapping1 + '\t' + answer + '\t' + multiReply)
            except:
                df_result.loc[iData] = [transDlg.mChatData[iData],  # 原文
                                        '执行出错',  # 中文译文
                                        '执行出错',  # 译文映射后句子
                                        '执行出错',  # 中文回复语
                                        '执行出错',  # 原语种回复语
                                        '执行出错',  # 链接
                                        ifMult2Cn]  # 多到中是否读取缓存成功
                self._signal.emit(str(iData) + '\t' + '执行出错' + '\t' + '执行出错' + '\t' + '执行出错' + '\t' + '执行出错')
            time.sleep(0.01)
            iData += 1
        df_result.to_excel(os.path.join(transDlg.mTestDataDir, 'result-'+str(time.strftime("%Y-%m-%d-%H-%M-%S", time.localtime()))+'.xlsx'), index=False)


class ChatDlg(QDialog, Ui_ChatDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("")
        self.setupUi(self)
        self.setFixedSize(self.size())
        '''解析原文'''
        for line in transDlg.mChatData:
            self.textBrowser_ori.append(line)
        '''槽函数'''
        self.toolButton_go.pressed.connect(self.goTrans)
        self.listWidget_multiReply.currentRowChanged[int].connect(self.falseClicked)

    def goTrans(self):
        '''原文翻译+映射1'''
        self.toolButton_go.setEnabled(False)
        self.thread_chat = Runthread_Chat()
        # 连接信号
        self.thread_chat._signal.connect(self.call_backlog_chat)  # 进程连接回传到GUI的事件
        # 开始线程
        self.thread_chat.start()


    def falseClicked(self, idx):
        if idx < 0:
            return
        # 移动光标
        lengthData = len(transDlg.mChatData)
        self.textBrowser_ori.moveCursor(QTextCursor.End)
        self.textBrowser_oriTrans.moveCursor(QTextCursor.End)
        self.textBrowser_oriTransMap1.moveCursor(QTextCursor.End)
        self.textBrowser_cnReply.moveCursor(QTextCursor.End)
        for i in range(lengthData + 40 - 1 - idx):
            self.textBrowser_ori.moveCursor(QTextCursor.Up)
            self.textBrowser_oriTrans.moveCursor(QTextCursor.Up)
            self.textBrowser_oriTransMap1.moveCursor(QTextCursor.Up)
            self.textBrowser_cnReply.moveCursor(QTextCursor.Up)

    def call_backlog_chat(self, msg):
        msgList = msg.split('\t')
        idx = int(msgList[0])
        res = msgList[1]
        lineMapping1 = msgList[2]
        answer=msgList[3]
        multiReply=msgList[4]
        self.progressBar_trans.setValue(math.ceil((idx + 1) * 100 / len(transDlg.mChatData)))
        self.textBrowser_oriTrans.append(res)
        self.textBrowser_oriTransMap1.append(lineMapping1)
        self.progressBar_cnReply.setValue(math.ceil((idx + 1) * 100 / len(transDlg.mChatData)))
        self.progressBar_multiReply.setValue(math.ceil((idx + 1) * 100 / len(transDlg.mChatData)))
        self.textBrowser_cnReply.append(answer)
        self.listWidget_multiReply.addItem(multiReply)
        if idx==len(transDlg.mChatData)-1:
            textLabel = '测试结果已保存至测试集相同文件夹下'
            self.label_resultSaved.setText(textLabel)
            for i in range(40):
                self.textBrowser_ori.append('')
                self.textBrowser_oriTrans.append('')
                self.textBrowser_oriTransMap1.append('')
                self.textBrowser_cnReply.append('')
            self.textBrowser_ori.moveCursor(QTextCursor.Start)
            self.textBrowser_oriTrans.moveCursor(QTextCursor.Start)
            self.textBrowser_oriTransMap1.moveCursor(QTextCursor.Start)
            self.textBrowser_cnReply.moveCursor(QTextCursor.Start)

    def closeEvent(self, event):
        if self.thread_chat.isRunning():
            reply=QMessageBox.warning(self, '警告:程序正在运行', '是否退出', QMessageBox.Yes|QMessageBox.No,QMessageBox.No)
            if reply==QMessageBox.No:
                event.ignore()
            else:
                self.thread_chat.working = False
                self.thread_chat.quit()  # 退出
                self.thread_chat.wait()
                event.accept()
        else:
            self.thread_chat.quit()  # 退出
            event.accept()

