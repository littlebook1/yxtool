from PyQt5.Qt import *
from ui.generated.transdlg_ui import Ui_TransDialog
import sys
import os
from tqdm import tqdm, trange
from PyQt5 import QtCore, QtGui, QtWidgets
from state import skillState, xlsxTagState, filePathState, cleanTagState, cleanEntityEmoji, addNoEntity, addSen, \
    transDlg, skin
from api.xunfei_trans import trans
from api.xunfei_nlu import getCnNlu, getCnReply
from core.nlu_mapper import standard_sent, slotNameMap, intentNameMap
import math
import zipfile
import re
import regex
import copy
import pandas as pd
import time


class Runthread_Trans(QtCore.QThread):
    #  通过类成员对象定义信号对象
    _signal = pyqtSignal(str)

    def __init__(self):
        super(Runthread_Trans, self).__init__()
        self.working = True

    # def __del__(self):
    #     self.working = False
    #     self.wait()

    def run(self):
        transDlg.loadMultDict()
        slotNameMapDict = slotNameMap(skillState.mSkill)
        df_result = pd.DataFrame(
            columns=["原文带标注", "原文去标注", "原文语义映射为同义词", "译文", "译文映射后句子", "译文语义", "槽值反翻译+第二次映射结果", "实体结果", "意图结果", "语义结果",
                     "链接", "多到中是否读取缓存成功", "中到多是否读取缓存成功"])
        iData=0
        while iData<len(transDlg.moriData) and self.working==True:
            '''原文翻译+映射1'''
            print(iData)
            try:
                res = transDlg.multDict[skillState.mLang + '2cn'][transDlg.moriData[iData]]
                ifMult2Cn = True
            except:
                res = trans(transDlg.moriData[iData], skillState.mLang, 'cn')
                ifMult2Cn = False
            try:
                transDlg.mtransList.append(res)
                lineMapping1 = standard_sent(res, transDlg.mResMappingFirst)
                transDlg.mtransMap1.append(lineMapping1)
                '''映射为标准词'''
                # 原文实体映射为标准词
                oriSlots = transDlg.moriEntity[iData]
                oriStandardSlots = {}
                for slotName in oriSlots:
                    if slotName not in oriStandardSlots:
                        oriStandardSlots[slotName] = set()
                        for slotValue in oriSlots[slotName]:
                            if slotValue in transDlg.mResMappingThird:
                                lineCorrect = transDlg.mResMappingThird[slotValue]
                            else:
                                lineCorrect = slotValue
                            oriStandardSlots[slotName].add(lineCorrect.lower())
                    else:
                        for slotValue in oriSlots[slotName]:
                            if slotValue in transDlg.mResMappingThird:
                                lineCorrect = transDlg.mResMappingThird[slotValue]
                            else:
                                lineCorrect = slotValue
                            oriStandardSlots[slotName].add(lineCorrect.lower())
                transDlg.moriEntityMap3.append(oriStandardSlots)
                '''中文语义理解'''
                ner, intent, url = getCnNlu(lineMapping1, iData)
                if ner == '数据据识':
                    transDlg.mtransMap1Entity.append('数据据识')
                    transDlg.mtransMap1Intent.append('数据据识')
                    transDlg.murlList.append(url)
                    entityText = '数据据识'
                    intentText = '数据据识'
                    transDlg.mtransMap1Map2.append('数据据识')
                    slotsMtText = '数据据识'
                    transDlg.mtransEntityMap3.append('数据据识')
                    transStandardSlotsText = '数据据识'
                    transDlg.mtransIntentStandard.append('数据据识')
                    intentMt = '数据据识'
                    transDlg.mintentResult.append(False)
                    transDlg.mentityResult.append(False)
                    intentResultText = 'False'
                    entityResultText = 'False'
                    nluResult = 'False'
                    ifCn2Mult='数据据识'
                else:
                    '''反翻译+协议映射+翻译纠错'''
                    slotCN = {}
                    for slotCNname in ner:
                        if slotCNname not in slotCN:
                            slotCN[slotCNname] = {ner[slotCNname]}
                        else:
                            slotCN[slotCNname].add(ner[slotCNname])
                    transDlg.mtransMap1Entity.append(slotCN)
                    transDlg.mtransMap1Intent.append(intent)
                    transDlg.murlList.append(url)
                    entityText = str(slotCN)
                    intentText = str(intent)
                    slotsMt = {}
                    ifCn2Mult=True
                    for slotCNname in slotCN:
                        if slotCNname not in slotNameMapDict:
                            # slotsMt[slotCNname + '(多语种槽位无法对应的中文槽位)'] = slotCN[slotCNname]
                            continue
                        slotMtName = slotNameMapDict[slotCNname]
                        if slotMtName not in slotsMt:
                            slotsMt[slotMtName] = set()
                            for slotValue in slotCN[slotCNname]:
                                try:
                                    slotMtValueTrans = transDlg.multDict['cn2' + skillState.mLang][slotValue]
                                except:
                                    slotMtValueTrans = trans(slotValue, 'cn', skillState.mLang).lower()
                                    ifCn2Mult = False
                                slotMtValueTrans = slotMtValueTrans.strip()
                                if slotMtValueTrans[-1] == '.':
                                    slotMtValueTrans = slotMtValueTrans[:-1]
                                slotMtValueTrans = slotMtValueTrans.lower()
                                if slotMtValueTrans in transDlg.mResMappingSecond:
                                    slotMtValueTransCorrect = transDlg.mResMappingSecond[slotMtValueTrans]
                                else:
                                    slotMtValueTransCorrect = slotMtValueTrans
                                slotsMt[slotMtName].add(slotMtValueTransCorrect)
                        else:
                            for slotValue in slotCN[slotCNname]:
                                try:
                                    slotMtValueTrans = transDlg.multDict['cn2' + skillState.mLang][slotValue]
                                except:
                                    slotMtValueTrans = trans(slotValue, 'cn', skillState.mLang).lower()
                                    ifCn2Mult = False
                                if slotMtValueTrans[-1] == '.':
                                    slotMtValueTrans = slotMtValueTrans[:-1]
                                slotMtValueTrans = slotMtValueTrans.lower()
                                if slotMtValueTrans in transDlg.mResMappingSecond:
                                    slotMtValueTransCorrect = transDlg.mResMappingSecond[slotMtValueTrans]
                                else:
                                    slotMtValueTransCorrect = slotMtValueTrans
                                slotsMt[slotMtName].add(slotMtValueTransCorrect)
                    transDlg.mtransMap1Map2.append(slotsMt)
                    slotsMtText = str(slotsMt)
                    transSlots = slotsMt
                    transStandardSlots = {}
                    for slotName in transSlots:
                        if slotName not in transStandardSlots:
                            transStandardSlots[slotName] = set()
                            for slotValue in transSlots[slotName]:
                                if slotValue in transDlg.mResMappingThird:
                                    lineCorrect = transDlg.mResMappingThird[slotValue]
                                else:
                                    lineCorrect = slotValue
                                transStandardSlots[slotName].add(lineCorrect.lower())
                        else:
                            for slotValue in transSlots[slotName]:
                                if slotValue in transDlg.mResMappingThird:
                                    lineCorrect = transDlg.mResMappingThird[slotValue]
                                else:
                                    lineCorrect = slotValue
                                transStandardSlots[slotName].add(lineCorrect.lower())
                    transDlg.mtransEntityMap3.append(transStandardSlots)
                    transStandardSlotsText = str(transStandardSlots)
                    # 翻译路线协议映射
                    if skillState.mSkill in ['cmd', 'trans']:
                        intentNameMapDict = intentNameMap(skillState.mSkill)
                        if intent in intentNameMapDict:
                            intentMt = intentNameMapDict[intent]
                        else:
                            # intentMt = str(intent) + '(多语种意图无法对应的中文意图)'
                            intentMt = intent
                    else:
                        intentMt = intent
                    transDlg.mtransIntentStandard.append(intentMt)
                    '''实体结果+意图结果'''
                    if intentMt == transDlg.moriIntent[iData]:
                        transDlg.mintentResult.append(True)
                        intentResultText = 'True'
                    else:
                        transDlg.mintentResult.append(False)
                        intentResultText = 'False'
                    if oriStandardSlots == transStandardSlots:
                        transDlg.mentityResult.append(True)
                        entityResultText = 'True'
                    else:
                        transDlg.mentityResult.append(False)
                        entityResultText = 'False'
                    if intentResultText == 'True' and entityResultText == 'True':
                        nluResult = 'True'
                    else:
                        nluResult = 'False'
                df_result.loc[iData] = [transDlg.mTestData[iData],  # 原文带标注
                                      transDlg.moriData[iData],  # 原文去标注
                                      oriStandardSlots,  # 原文语义映射为同义词
                                      res,  # 译文
                                      lineMapping1,  # 译文映射后句子
                                      [entityText, intentText],  # 译文语义
                                      [transStandardSlotsText, intentMt],
                                      # 槽值反翻译+第二次映射结果
                                      entityResultText,  # 实体结果
                                      intentResultText,  # 意图结果
                                      nluResult,  # 语义结果
                                      url,  # 链接
                                      ifMult2Cn,  # 多到中是否读取缓存成功
                                      ifCn2Mult]  # 中到多是否读取缓存成功
                self._signal.emit(
                    str(iData) + '\t' + res + '\t' + lineMapping1 + '\t' + entityText + '\t' + intentText + '\t' + slotsMtText + '\t' + str(
                        oriStandardSlots) + '\t' + transStandardSlotsText + '\t' + intentMt + '\t' + intentResultText + '\t' + entityResultText + '\t' + nluResult)
            except:
                df_result.loc[iData] = [transDlg.mTestData[iData],  # 原文带标注
                                        transDlg.moriData[iData],  # 原文去标注
                                        '执行出错',  # 原文语义映射为同义词
                                        '执行出错',  # 译文
                                        '执行出错',  # 译文映射后句子
                                        '执行出错',  # 译文语义
                                        '执行出错',  # 槽值反翻译+第二次映射结果
                                        '执行出错',  # 实体结果
                                        '执行出错',  # 意图结果
                                        '执行出错',  # 语义结果
                                        '执行出错',  # 链接
                                        ifMult2Cn,  # 多到中是否读取缓存成功
                                        '执行出错']  # 中到多是否读取缓存成功
                self._signal.emit(
                    str(iData) + '\t' + '执行出错' + '\t' + '执行出错' + '\t' + '执行出错' + '\t' + '执行出错' + '\t' + '执行出错' + '\t' + str(
                        '执行出错') + '\t' + '执行出错' + '\t' + '执行出错' + '\t' + '执行出错' + '\t' + '执行出错' + '\t' + '执行出错')
            time.sleep(0.01)
            iData += 1
        df_result.to_excel(os.path.join(transDlg.mTestDataDir, 'result-'+str(time.strftime("%Y-%m-%d-%H-%M-%S", time.localtime()))+'.xlsx'), index=False)


# 测试结果已保存至测试集相同文件夹下
class TransDlg(QDialog, Ui_TransDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("")
        self.setupUi(self)
        self.setFixedSize(self.size())
        '''解析原文'''
        self.thread_trans = Runthread_Trans()
        entComp = re.compile(r'[[](.*?)[]]', re.S)
        labelComp = re.compile(r'[(](.*?)[)]', re.S)
        transDlg.moriData = []
        transDlg.moriEntity = []
        transDlg.moriIntent = []
        transDlg.mtransList = []
        transDlg.mtransMap1 = []
        transDlg.mtransMap1Entity = []
        transDlg.mtransMap1Intent = []
        transDlg.murlList = []
        transDlg.mtransMap1Map2 = []
        transDlg.moriEntityMap3 = []
        transDlg.mtransEntityMap3 = []
        transDlg.mtransIntentStandard = []
        transDlg.mentityResult = []
        transDlg.mintentResult = []
        for data in transDlg.mTestData:
            transDlg.moriIntent.append(data[1])
            nerLine = ' '.join(data[0].split())
            entList = re.findall(entComp, nerLine)
            labelList = re.findall(labelComp, nerLine)
            NERDict = {}
            for i in range(len(entList)):
                if labelList[i] not in NERDict:
                    NERDict[labelList[i]] = {entList[i].lower()}
                else:
                    NERDict[labelList[i]].add(entList[i].lower())
            transDlg.moriEntity.append(NERDict)
            nerLine = nerLine.replace('[', '').replace(']', '')
            for i in range(len(entList)):
                nerLine = nerLine.replace('(' + str(labelList[i]) + ')', '')
            transDlg.moriData.append(nerLine)
            self.textBrowser_ori.append(nerLine)
            self.textBrowser_oriEntity.append(str(NERDict))
            self.textBrowser_oriIntent.append(data[1])
        '''槽函数'''
        self.toolButton_go.pressed.connect(self.goTrans)
        self.listWidget_result.currentRowChanged[int].connect(self.falseClicked)

    def goTrans(self):

        self.toolButton_go.setEnabled(False)
        self.thread_trans = Runthread_Trans()
        # 连接信号
        self.thread_trans._signal.connect(self.call_backlog_trans)  # 进程连接回传到GUI的事件
        # 开始线程
        self.thread_trans.start()

    def call_backlog_trans(self, msg):
        msgList = msg.split('\t')
        idx = int(msgList[0])
        res = msgList[1]
        lineMapping1 = msgList[2]
        entityText = msgList[3]
        intentText = msgList[4]
        slotsMtText = msgList[5]
        oriStandardSlotsText = msgList[6]
        transStandardSlotsText = msgList[7]
        intentMtText = msgList[8]
        intentResultText = msgList[9]
        entityResultText = msgList[10]
        nluResultText = msgList[11]
        self.progressBar_trans.setValue(math.ceil((idx + 1) * 100 / len(transDlg.moriData)))
        self.textBrowser_oriTrans.append(res)
        self.textBrowser_oriTransMap1.append(lineMapping1)
        self.progressBar_nlu.setValue(math.ceil((idx + 1) * 100 / len(transDlg.moriData)))
        self.textBrowser_cnEntity.append(entityText)
        self.textBrowser_cnIntent.append(intentText)
        self.progressBar_antiTrans.setValue(math.ceil((idx + 1) * 100 / len(transDlg.moriData)))
        self.textBrowser_cnEntityAntiTransMap2.append(slotsMtText)
        self.textBrowser_oriEntityResult.append(oriStandardSlotsText)
        self.textBrowser_transEntityResult.append(transStandardSlotsText)
        self.textBrowser_transIntent.append(intentMtText)
        self.textBrowser_intentComp.append(intentResultText)
        self.textBrowser_entityComp.append(entityResultText)
        self.listWidget_result.addItem(nluResultText)
        if idx == len(transDlg.moriData) - 1:
            textLabel = '测试结果已保存至测试集相同文件夹下'
            self.label_resultSaved.setText(textLabel)
            for i in range(25):
                self.textBrowser_ori.append('')
                self.textBrowser_oriTrans.append('')
                self.textBrowser_oriTransMap1.append('')
                self.textBrowser_oriEntity.append('')
                self.textBrowser_cnEntity.append('')
                self.textBrowser_cnIntent.append('')
                self.textBrowser_oriIntent.append('')
                self.textBrowser_cnEntityAntiTransMap2.append('')
                self.textBrowser_oriEntityResult.append('')
                self.textBrowser_transEntityResult.append('')
                self.textBrowser_transIntent.append('')
                self.textBrowser_entityComp.append('')
                self.textBrowser_intentComp.append('')
            self.textBrowser_ori.moveCursor(QTextCursor.Start)
            self.textBrowser_oriTrans.moveCursor(QTextCursor.Start)
            self.textBrowser_oriTransMap1.moveCursor(QTextCursor.Start)
            self.textBrowser_oriEntity.moveCursor(QTextCursor.Start)
            self.textBrowser_cnEntity.moveCursor(QTextCursor.Start)
            self.textBrowser_cnIntent.moveCursor(QTextCursor.Start)
            self.textBrowser_oriIntent.moveCursor(QTextCursor.Start)
            self.textBrowser_cnEntityAntiTransMap2.moveCursor(QTextCursor.Start)
            self.textBrowser_oriEntityResult.moveCursor(QTextCursor.Start)
            self.textBrowser_transEntityResult.moveCursor(QTextCursor.Start)
            self.textBrowser_transIntent.moveCursor(QTextCursor.Start)
            self.textBrowser_entityComp.moveCursor(QTextCursor.Start)
            self.textBrowser_intentComp.moveCursor(QTextCursor.Start)

    def falseClicked(self, idx):
        if idx < 0:
            return
        # 移动光标
        lengthData = len(transDlg.moriData)
        self.textBrowser_ori.moveCursor(QTextCursor.End)
        self.textBrowser_oriTrans.moveCursor(QTextCursor.End)
        self.textBrowser_oriTransMap1.moveCursor(QTextCursor.End)
        self.textBrowser_oriEntity.moveCursor(QTextCursor.End)
        self.textBrowser_cnEntity.moveCursor(QTextCursor.End)
        self.textBrowser_cnIntent.moveCursor(QTextCursor.End)
        self.textBrowser_oriIntent.moveCursor(QTextCursor.End)
        self.textBrowser_cnEntityAntiTransMap2.moveCursor(QTextCursor.End)
        self.textBrowser_oriEntityResult.moveCursor(QTextCursor.End)
        self.textBrowser_transEntityResult.moveCursor(QTextCursor.End)
        self.textBrowser_transIntent.moveCursor(QTextCursor.End)
        self.textBrowser_entityComp.moveCursor(QTextCursor.End)
        self.textBrowser_intentComp.moveCursor(QTextCursor.End)
        for i in range(lengthData + 25 - 1 - idx):
            self.textBrowser_ori.moveCursor(QTextCursor.Up)
            self.textBrowser_oriTrans.moveCursor(QTextCursor.Up)
            self.textBrowser_oriTransMap1.moveCursor(QTextCursor.Up)
            self.textBrowser_oriEntity.moveCursor(QTextCursor.Up)
            self.textBrowser_cnEntity.moveCursor(QTextCursor.Up)
            self.textBrowser_cnIntent.moveCursor(QTextCursor.Up)
            self.textBrowser_oriIntent.moveCursor(QTextCursor.Up)
            self.textBrowser_cnEntityAntiTransMap2.moveCursor(QTextCursor.Up)
            self.textBrowser_oriEntityResult.moveCursor(QTextCursor.Up)
            self.textBrowser_transEntityResult.moveCursor(QTextCursor.Up)
            self.textBrowser_transIntent.moveCursor(QTextCursor.Up)
            self.textBrowser_entityComp.moveCursor(QTextCursor.Up)
            self.textBrowser_intentComp.moveCursor(QTextCursor.Up)

    def closeEvent(self, event):
        if self.thread_trans.isRunning():
            reply=QMessageBox.warning(self, '警告:程序正在运行', '是否退出', QMessageBox.Yes|QMessageBox.No,QMessageBox.No)
            if reply==QMessageBox.No:
                event.ignore()
            else:
                self.thread_trans.working = False
                self.thread_trans.quit()  # 退出
                self.thread_trans.wait()
                event.accept()
        else:
            self.thread_trans.quit()  # 退出
            event.accept()
