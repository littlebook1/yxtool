import time

from PyQt5.Qt import *
import sys
import os
from tqdm import tqdm,trange

import state
from augtool import Ui_Form
from PyQt5 import QtCore, QtGui, QtWidgets
from state import skillState, xlsxTagState, filePathState, cleanTagState, cleanEntityEmoji, addNoEntity, addSen,transRoute,transDlg,skin
import math
import zipfile
import re
import regex
import copy
from pageSkillChange import *
from pageXlsx2Txt import *
from pageCleanData import *
from pageCleanEmoji import *
from pageAddSen import *
from pageTransRoute import *
from pageTransDlg import *
from pageHelp import *
from pageReply import *
import pygame
import ctypes
# from PyQt5.QtMultimediaWidgets import QVideoWidget
from PyQt5.QtMultimedia import QMediaContent, QMediaPlayer
from PyQt5.QtMultimediaWidgets import QVideoWidget
from trans import TransDlg
from chat import ChatDlg
import random
import shutil
ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("myappid")
MUSIC_ENDED = pygame.USEREVENT + 1


class YXWindow(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("")
        self.setupUi(self)
        self.setFixedSize(self.size())
        '''背景图片'''
        palette = QtGui.QPalette()
        palette.setColor(self.backgroundRole(), QColor(180, 60, 20))  # 设置背景颜色
        self.setPalette(palette)
        '''初始化控件'''
        self.iconUntrans = QtGui.QIcon()
        self.iconUntrans.addPixmap(QtGui.QPixmap(":/yx/source/form_untrans.jpg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.iconTrans = QtGui.QIcon()
        self.iconTrans.addPixmap(QtGui.QPixmap(":/yx/source/form_transed.jpg"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        '''技能语种选择'''
        self.radioButton_en.setChecked(True)
        self.radioButton_customized.setChecked(True)
        for skill in skillState.mRouteDict[skillState.mRoute]:
            self.comboBox_skill.addItem(skillState.mSkillTransDict[skill])
        self.textBrowser_tag_slot.setText('\n'.join(skillState.mSkillDict[skillState.mSkill]['ner']))
        self.textBrowser_tag_intent.setText('\n'.join(skillState.mSkillDict[skillState.mSkill]['intent']))
        '''xls转txt,zip界面'''
        self.toolButton_tag1_xlsx2txt.setEnabled(False)
        self.toolButton_tag1_txt2zip.setEnabled(False)
        '''数据集格式清洗界面'''
        self.radioButton_tag2_ner.setChecked(True)
        self.toolButton_tag2_checkData.setEnabled(False)
        self.toolButton_tag2_saveLabeledData.setEnabled(False)
        self.listWidget_tag2_entity.addItems(skillState.mSkillDict[skillState.mSkill]['ner'])
        '''实体库颜文字清洗'''
        self.toolButton_tag3_saveEntityData.setEnabled(False)
        self.toolButton_tag3_emojiEntity2Top.setEnabled(False)
        self.toolButton_tag3_emojiEntityUp.setEnabled(False)
        self.toolButton_tag3_emojiEntityDown.setEnabled(False)
        self.toolButton_tag3_emojiEntity2Bottom.setEnabled(False)
        '''非实体词比对'''
        self.toolButton_tag4_addNoEntity.setEnabled(False)
        '''训练集补充句式'''
        self.toolButton_tag5_openTestDataAddSen.setEnabled(False)
        self.toolButton_tag5_createSen.setEnabled(False)
        self.toolButton_tag5_saveTrainDataAddSen.setEnabled(False)
        self.toolButton_tag5_addSen.setEnabled(False)
        '''翻译方案可视化'''
        self.tab_transStepView.setEnabled(False)
        self.tab_tool.setEnabled(False)
        self.toolButton_tab6_getNLU.setEnabled(False)
        self.toolButton_tab6_tans.setEnabled(False)
        self.toolButton_tab6_mapping1.setEnabled(False)
        self.toolButton_tab6_cnNlu.setEnabled(False)
        self.toolButton_tab6_antiTrans_ner.setEnabled(False)
        self.toolButton_tab6_agreementMap_ner.setEnabled(False)
        self.toolButton_tab6_transCorrect.setEnabled(False)
        self.toolButton_tab6_agreementMap_intent.setEnabled(False)
        self.toolButton_tab6_nerCompare.setEnabled(False)
        self.toolButton_tab6_intentCompare.setEnabled(False)
        self.toolButton_tab6_ner2standard.setEnabled(False)
        '''翻译方案可视化2'''
        self.tab_transStepView2rd.setEnabled(False)
        '''回复语检索'''
        self.lineEdit_reply_singleLine.setEnabled(False)
        self.toolButton_reply_singleReply.setEnabled(False)
        self.toolButton_reply_openTestNlu.setEnabled(False)
        self.toolButton_reply_saveReply.setEnabled(False)
        self.toolButton_reply_batchReply.setEnabled(False)
        '''皮肤选择'''
        self.iconPlay = QtGui.QIcon()
        self.iconPlay.addPixmap(QtGui.QPixmap(":/yx/source/forward.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.iconPause = QtGui.QIcon()
        self.iconPause.addPixmap(QtGui.QPixmap(":/yx/source/pause.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.iconLoop = QtGui.QIcon()
        self.iconLoop.addPixmap(QtGui.QPixmap(":/yx/source/loop.webp"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.iconRandom = QtGui.QIcon()
        self.iconRandom.addPixmap(QtGui.QPixmap(":/yx/source/random.webp"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.iconSingle = QtGui.QIcon()
        self.iconSingle.addPixmap(QtGui.QPixmap(":/yx/source/loopSingle.webp"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.listWidget_song.setEnabled(False)
        self.toolButton_last.setEnabled(False)
        self.toolButton_play.setEnabled(False)
        self.toolButton_next.setEnabled(False)
        self.horizontalSlider_songProgress.setEnabled(False)
        self.toolButton_playMode.setEnabled(False)
        self.toolButton_mv.setEnabled(False)
        self.verticalSlider_voice.setEnabled(False)
        if skin.ifPure:
            self.listWidget_skinSeries.addItems(['默认'])
            self.listWidget_skinName.addItems(['多语种'])
        else:
            self.listWidget_skinSeries.addItems(['默认','电视剧','动漫'])
            self.listWidget_skinName.addItems(['多语种', 'bilibili', '英雄联盟', '哈尔滨'])
            self.zSource=zipfile.ZipFile(self.resource_path('source.zip'),'r')
        self.listWidget_skinSeries.setCurrentRow(0)
        self.listWidget_skinName.setCurrentRow(0)
        self.skinImageLeft=QtGui.QPixmap(skin.mNameDict[skin.mName]['image'][0]+'.jpg')
        self.skinImageRight = QtGui.QPixmap(skin.mNameDict[skin.mName]['image'][1]+'.jpg')
        self.label_icon.setPixmap(self.skinImageLeft.scaled(self.label_icon.size(),Qt.KeepAspectRatio,Qt.SmoothTransformation))
        self.label_skinView.setPixmap(self.skinImageLeft.scaled(self.label_skinView.size(),Qt.KeepAspectRatio,Qt.SmoothTransformation))
        self.label_multiSkin.setPixmap(self.skinImageRight.scaled(self.label_multiSkin.size(),Qt.KeepAspectRatio,Qt.SmoothTransformation))
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.set_endevent(MUSIC_ENDED)
        pygame.mixer.music.set_volume(skin.mVoice)
        '''使用说明'''
        self.textBrowser_help.setText(help())
        '''设置连接信号'''
        '''技能选择'''
        for lang in ['en', 'ja', 'ru', 'fr', 'es', 'ar', 'ko', 'de', 'th', 'it', 'vi', 'pt', 'hi', 'cn']:
            getattr(self, f'radioButton_{lang}').pressed.connect(lambda l=lang: self.langSelect(l))
        self.radioButton_customized.pressed.connect(self.customizedSelect)
        self.radioButton_trans.pressed.connect(self.translationSelect)
        self.comboBox_skill.currentIndexChanged[int].connect(self.skillSelect)
        # self.comboBox_skill.activated[int].connect(self.skillSelect)
        '''xlsx格式转换界面'''
        self.toolButton_tag1_openXlsxDir.pressed.connect(self.openXlsxDir)
        self.listWidget_tag1_xlsx.itemClicked[QListWidgetItem].connect(self.xlsxItemClicked)
        self.toolButton_tag1_xlsx2txt.pressed.connect(self.xlsx2txt)
        self.toolButton_tag1_txt2zip.pressed.connect(self.txt2zip)
        '''数据集格式清洗'''
        self.radioButton_tag2_ner.pressed.connect(nerSelect)
        self.radioButton_tag2_intent.pressed.connect(intentSelect)
        self.radioButton_tag2_reply.pressed.connect(replySelect)
        self.toolButton_tag2_openLabeledData.pressed.connect(self.openLabeledData)
        self.toolButton_tag2_checkData.pressed.connect(self.checkLabeledData)
        self.listWidget_tag2_errorData.currentRowChanged[int].connect(self.errorItemClicked)
        self.listWidget_tag2_entity.itemClicked[QListWidgetItem].connect(self.skillItemClicked)
        self.toolButton_tag2_saveLabeledData.pressed.connect(self.saveLabeledData)
        '''实体库颜文字清洗'''
        self.toolButton_tag3_openEntityData.pressed.connect(self.openEntityData)
        self.toolButton_tag3_saveEntityData.pressed.connect(self.saveEntityData)
        self.toolButton_tag3_emojiEntity2Top.pressed.connect(self.topEntityData)
        self.toolButton_tag3_emojiEntity2Bottom.pressed.connect(self.bottomEntityData)
        self.toolButton_tag3_emojiEntityUp.pressed.connect(self.upEntityData)
        self.toolButton_tag3_emojiEntityDown.pressed.connect(self.downEntityData)
        '''非实体词比对'''
        self.toolButton_tag4_openTrainData.pressed.connect(self.openNoEntityTrainData)
        self.toolButton_tag4_openTestData.pressed.connect(self.openNoEntityTestData)
        self.toolButton_tag4_addNoEntity.pressed.connect(self.checkNoEntity)
        '''训练集补充句式'''
        self.toolButton_tag5_openResultAddSen.pressed.connect(self.openResult)
        self.toolButton_tag5_openTestDataAddSen.pressed.connect(self.openTestData)
        self.toolButton_tag5_openTrainDataOri.pressed.connect(self.openTrainDataOri)
        self.toolButton_tag5_createSen.pressed.connect(self.createSen)
        self.toolButton_tag5_addSen.pressed.connect(self.addSen)
        self.toolButton_tag5_saveTrainDataAddSen.pressed.connect(self.saveTrainDataAddSen)
        '''翻译方案可视化'''
        self.toolButton_tab6_openTestData.pressed.connect(self.openTestDataTrans)
        self.textEdit_tab6_testData.textChanged.connect(self.testDataChangedTrans)
        self.toolButton_tab6_getNLU.pressed.connect(self.getOriNLUTrans)
        self.toolButton_tab6_tans.pressed.connect(self.multi2cnTrans)
        self.toolButton_tab6_openMapping1.pressed.connect(self.openMapping1Trans)
        self.textEdit_tab6_mapping1.textChanged.connect(self.mapping1ChangedTrans)
        self.toolButton_tab6_mapping1.pressed.connect(self.mapping1Trans)
        self.toolButton_tab6_cnNlu.pressed.connect(self.cnNluTrans)
        self.toolButton_tab6_antiTrans_ner.pressed.connect(self.cn2multiTrans)
        self.toolButton_tab6_agreementMap_ner.pressed.connect(self.agreementMapNerTrans)
        self.toolButton_tab6_openMapping2.pressed.connect(self.openMapping2Trans)
        self.textEdit_tab6_mapping2.textChanged.connect(self.mapping2ChangedTrans)
        self.toolButton_tab6_transCorrect.pressed.connect(self.mapping2Trans)
        self.toolButton_tab6_openMapping3.pressed.connect(self.openMapping3Trans)
        self.textEdit_tab6_mapping3.textChanged.connect(self.mapping3ChangedTrans)
        self.toolButton_tab6_ner2standard.pressed.connect(self.ner2standardTrans)
        self.toolButton_tab6_nerCompare.pressed.connect(self.nerCompareTrans)
        self.toolButton_tab6_agreementMap_intent.pressed.connect(self.agreementMapIntentTrans)
        self.toolButton_tab6_intentCompare.pressed.connect(self.intentCompareTrans)
        self.toolButton_tab8_switch.pressed.connect(self.ori2resExchangedTrans)
        self.toolButton_tab8_trans.pressed.connect(self.transSingalSenTrans)
        self.toolButton_tab8_nluTest.pressed.connect(self.nluSingalSenTrans)
        '''翻译方案可视化2'''
        self.toolButton_tab7_start.pressed.connect(self.startTransRoute)
        self.toolButton_tab7_openMapping1.pressed.connect(self.openMapping1Trans2rd)
        self.toolButton_tab7_openMapping2.pressed.connect(self.openMapping2Trans2rd)
        self.toolButton_tab7_openMapping3.pressed.connect(self.openMapping3Trans2rd)
        self.toolButton_tab7_openTestData.pressed.connect(self.openTestDataTrans2rd)
        '''回复语检索'''
        self.toolButton_reply_openTemplate.pressed.connect(self.openTemplate)
        self.toolButton_reply_analysisTemplate.pressed.connect(self.analysisTemplate)
        self.listWidget_reply_intentTemplate.currentRowChanged[int].connect(self.intentTemplateClicked)
        self.listWidget_reply_slotsTemplate.currentRowChanged[int].connect(self.slotsTemplateClicked)
        self.toolButton_reply_singleReply.pressed.connect(self.singleReply)
        self.toolButton_reply_openTestNlu.pressed.connect(self.openTestNlu)
        self.toolButton_reply_saveReply.pressed.connect(self.saveReply)
        self.toolButton_reply_batchReply.pressed.connect(self.batchReply)
        self.listWidget_reply_testNlu.currentRowChanged[int].connect(self.testNluClicked)
        self.listWidget_reply_saveReply.currentRowChanged[int].connect(self.saveReplyClicked)
        '''皮肤选择'''
        # self.listWidget_skinSeries.currentRowChanged[int].connect(self.skinSeriesClicked)
        self.listWidget_skinSeries.itemClicked.connect(self.skinSeriesClicked)
        self.listWidget_skinName.itemClicked.connect(self.skinNameClicked)
        self.listWidget_song.itemClicked.connect(self.songClicked)
        self.skinSeriesLastIdx=0
        self.skinNameLastIdx=0
        self.songLastIdx=0
        self.toolButton_play.pressed.connect(self.play2pauseSong)
        self.toolButton_last.pressed.connect(self.lastSong)
        self.toolButton_next.pressed.connect(self.nextSong)
        self.toolButton_playMode.pressed.connect(self.playModeSet)
        self.verticalSlider_voice.valueChanged[int].connect(self.voiceSet)
        self.toolButton_mv.pressed.connect(self.playMV)
        self.horizontalSlider_songProgress.sliderMoved[int].connect(self.songProgressSet)
        self.timer=QTimer(self)
        self.timer.timeout.connect(self.songAdvance)

    '''主界面技能选择'''
    def langSelect(self, lang: str):
        skillState.mLang = lang
        if transRoute.mMulti2CN == 1:
            self.label_tab8_oriLanguage.setText(skillState.mLangDict[skillState.mLang])
            self.label_tab8_resultLanguage.setText('中')
        else:
            self.label_tab8_oriLanguage.setText('中')
            self.label_tab8_resultLanguage.setText(skillState.mLangDict[skillState.mLang])

    def customizedSelect(self):
        if skillState.mRoute != 'customized':
            skillState.mRoute = 'customized'
            self.comboBox_skill.clear()
            for skill in skillState.mRouteDict[skillState.mRoute]:
                self.comboBox_skill.addItem(skillState.mSkillTransDict[skill])
            skillState.mSkill = 'app'
            self.textBrowser_tag_slot.setText('\n'.join(skillState.mSkillDict[skillState.mSkill]['ner']))
            self.textBrowser_tag_intent.setText('\n'.join(skillState.mSkillDict[skillState.mSkill]['intent']))
            self.tab_transStepView.setEnabled(False)
            self.tab_transStepView2rd.setEnabled(False)
            self.tab_tool.setEnabled(False)

    def translationSelect(self):
        if skillState.mRoute != 'translation':
            skillState.mRoute = 'translation'
            self.comboBox_skill.clear()
            for skill in skillState.mRouteDict[skillState.mRoute]:
                self.comboBox_skill.addItem(skillState.mSkillTransDict[skill])
            skillState.mSkill = 'joke'
            self.textBrowser_tag_slot.setText('\n'.join(skillState.mSkillDict[skillState.mSkill]['ner']))
            self.textBrowser_tag_intent.setText('\n'.join(skillState.mSkillDict[skillState.mSkill]['intent']))
            self.tab_transStepView.setEnabled(True)
            self.tab_transStepView2rd.setEnabled(True)
            self.tab_tool.setEnabled(True)

    def skillSelect(self, index):
        skillState.mSkill = skillState.mRouteDict[skillState.mRoute][index]
        self.textBrowser_tag_slot.setText('\n'.join(skillState.mSkillDict[skillState.mSkill]['ner']))
        self.textBrowser_tag_intent.setText('\n'.join(skillState.mSkillDict[skillState.mSkill]['intent']))
        self.listWidget_tag2_entity.clear()
        self.listWidget_tag2_entity.addItems(skillState.mSkillDict[skillState.mSkill]['ner'])
        if skillState.mSkill=='chat':
            self.tab_transStepView.setEnabled(False)
        else:
            self.tab_transStepView.setEnabled(True)
        self.textEdit_tab6_testData.clear()
        self.textEdit_tab7_testData.clear()
        self.textEdit_tab7_mapping1.clear()
        self.textEdit_tab7_mapping2.clear()
        self.textEdit_tab7_mapping3.clear()
        self.label_tab6_testData.setText('测试集路径：')
        self.label_tab7_testData.setText('测试集路径：')
        self.label_tab7_mapping1.setText('映射表1路径：')
        self.label_tab7_mapping2.setText('映射表2路径：')
        self.label_tab7_mapping3.setText('映射表3路径：')


    '''xlsx格式转换'''

    def openXlsxDir(self):
        xlsxPath = QFileDialog.getOpenFileNames(self, '批量打开xlsx文件', filePathState.mLastPath, 'Excel Files (*.xlsx)')[0]
        if xlsxPath != []:
            # 提取文件夹
            fileDir = '/'.join(xlsxPath[0].split('/')[:-1])
            filePathState.mLastPath = fileDir
            xlsxTagState.mXlsxDir = fileDir
            self.label_tag1_xlsxDir.setText('xlsx所在文件夹：' + xlsxTagState.mXlsxDir)
            self.label_tag1_txtDir.setText(os.path.join('txt所在文件夹：' + xlsxTagState.mXlsxDir, 'txt'))
            self.label_tag1_zipDir.setText(os.path.join('zip所在文件夹：' + xlsxTagState.mXlsxDir, 'zip'))
            # 清除所有item
            self.listWidget_tag1_xlsx.clear()
            self.textBrowser_tag1_txt.clear()
            self.textBrowser_tag1_zip.clear()
            fileNameList = []
            for file in xlsxPath:
                fileName = file.split('/')[-1].split('.')[0]
                fileNameList.append(fileName)
                xlsxTagState.mFileList = fileNameList
                self.listWidget_tag1_xlsx.addItem(fileName + '.xlsx')
                self.textBrowser_tag1_txt.append(fileName + '.txt')
                self.textBrowser_tag1_zip.append(fileName + '.zip')
            # 按钮可按状态
            self.toolButton_tag1_xlsx2txt.setIcon(self.iconUntrans)
            self.toolButton_tag1_xlsx2txt.setEnabled(True)
            self.toolButton_tag1_txt2zip.setIcon(self.iconUntrans)
            self.toolButton_tag1_txt2zip.setEnabled(False)

    def xlsx2txt(self):
        if not os.path.exists(os.path.join(xlsxTagState.mXlsxDir, 'txt')):
            os.makedirs(os.path.join(xlsxTagState.mXlsxDir, 'txt'))
        self.progressBar_tag1_xlsx2txt_whole.setValue(0)
        for iFile, fileName in enumerate(xlsxTagState.mFileList):
            txtFilePath = os.path.join(xlsxTagState.mXlsxDir, 'txt', fileName + '.txt')
            fTxt = open(txtFilePath, mode='w', encoding='utf-8-sig')
            xlsxFilePath = os.path.join(xlsxTagState.mXlsxDir, fileName + '.xlsx')
            nlu = getNLUfromXlsx(xlsxFilePath)
            if nlu is None:
                fTxt.close()
                QMessageBox.warning(self, '请检查' + xlsxFilePath, '表头标题错误', QMessageBox.Yes)
                return
            else:
                labelList = nlu[0]
                intentList = nlu[1]
                for idx in range(len(labelList)):
                    fTxt.write(labelList[idx] + '\t' + intentList[idx] + '\n')
                    self.progressBar_tag1_xlsx2txt_current.setValue(math.ceil((idx + 1) * 100 / len(labelList) - 1))
                fTxt.close()
                self.progressBar_tag1_xlsx2txt_whole.setValue(
                    math.ceil((iFile + 1) * 100 / len(xlsxTagState.mFileList)))
        # 按钮可按状态
        self.toolButton_tag1_xlsx2txt.setIcon(self.iconTrans)
        self.toolButton_tag1_xlsx2txt.setEnabled(True)
        self.toolButton_tag1_txt2zip.setIcon(self.iconUntrans)
        self.toolButton_tag1_txt2zip.setEnabled(True)

    def txt2zip(self):
        if not os.path.exists(os.path.join(xlsxTagState.mXlsxDir, 'zip')):
            os.makedirs(os.path.join(xlsxTagState.mXlsxDir, 'zip'))
        self.progressBar_tag1_txt2zip_whole.setValue(0)
        for iFile, fileName in enumerate(xlsxTagState.mFileList):
            self.progressBar_tag1_txt2zip_current.setValue(0)
            zipFilePath = os.path.join(xlsxTagState.mXlsxDir, 'zip', fileName + '.zip')
            zTxt = zipfile.ZipFile(zipFilePath, 'w')
            txtFilePath = os.path.join(xlsxTagState.mXlsxDir, 'txt', fileName + '.txt')
            parent_path, name = os.path.split(txtFilePath)
            zTxt.write(txtFilePath, arcname=name)
            zTxt.close()
            self.progressBar_tag1_txt2zip_current.setValue(100)
            self.progressBar_tag1_txt2zip_whole.setValue(math.ceil((iFile + 1) * 100 / len(xlsxTagState.mFileList)))
        # 按钮可按状态
        self.toolButton_tag1_xlsx2txt.setIcon(self.iconTrans)
        self.toolButton_tag1_xlsx2txt.setEnabled(True)
        self.toolButton_tag1_txt2zip.setIcon(self.iconTrans)
        self.toolButton_tag1_txt2zip.setEnabled(True)

    def xlsxItemClicked(self, item):
        # 解析result
        self.progressBar_tag1_xlsxPreview.setValue(0)
        xlsxFilePath = os.path.join(xlsxTagState.mXlsxDir, item.text().split('.')[0] + '.xlsx')
        nlu = getNLUfromXlsx(xlsxFilePath)
        if nlu is None:
            QMessageBox.warning(self, '请检查' + xlsxFilePath, '表头标题错误', QMessageBox.Yes)
            return
        else:
            labelList = nlu[0]
            intentList = nlu[1]
            for idx in range(len(labelList)):
                self.textBrowser_tag1_xls_content.append(labelList[idx] + '\t' + intentList[idx])
                self.progressBar_tag1_xlsxPreview.setValue(math.ceil((idx + 1) * 100 / len(labelList)))

    '''数据集格式清洗'''

    def openLabeledData(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开数据集txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.toolButton_tag2_saveLabeledData.setEnabled(True)
            cleanTagState.mDataPath = dataOriPath
            self.label_tag2_labeledData.setText('标注数据路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                data = fData.readlines()
            if data is not None:
                cleanTagState.mData = data
                self.textEdit_tag2_data.clear()
                self.progressBar_tag2_dataPreview.setValue(0)
                if len(data) == 0:
                    QMessageBox.warning(self, '数据集为空', '请检查数据集', QMessageBox.Yes)
                    self.progressBar_tag2_errordata.setValue(0)
                    self.toolButton_tag2_checkData.setIcon(self.iconUntrans)
                    self.toolButton_tag2_checkData.setEnabled(False)
                else:
                    for idx, line in enumerate(data):
                        self.textEdit_tag2_data.append(line.strip())
                        self.progressBar_tag2_dataPreview.setValue(math.ceil((idx + 1) * 100 / len(data)))
                    self.progressBar_tag2_errordata.setValue(0)
                    self.toolButton_tag2_checkData.setIcon(self.iconUntrans)
                    self.toolButton_tag2_checkData.setEnabled(True)
            else:
                QMessageBox.warning(self, '数据集读取错误', '请检查数据集', QMessageBox.Yes)

    def saveLabeledData(self):
        if cleanTagState.mDataPath != '':
            data = self.textEdit_tag2_data.toPlainText().split('\n')
            dataOriPath = cleanTagState.mDataPath
            with open(dataOriPath, mode='w', encoding='utf-8-sig') as fData:
                for line in data:
                    line = line.replace('## ', '') + '\n'
                    fData.write(line)
            QMessageBox.information(self, '保存', '数据集保存成功', QMessageBox.Yes)

    def checkLabeledData(self):
        self.toolButton_tag2_checkData.setIcon(self.iconUntrans)
        data = self.textEdit_tag2_data.toPlainText().split('\n')
        cleanTagState.mData = data
        cleanTagState.mErrorData = []
        cleanTagState.mSkillDict = cleanTagState.getSkillDict()
        self.listWidget_tag2_errorData.clear()
        self.textBrowser_tag2_entity.clear()
        if cleanTagState.mDataForm in ['ner','intent']:
            self.textEdit_tag2_data.clear()
            for idx, line in enumerate(data):
                line = line.strip()
                line = line.replace('## ', '')
                self.progressBar_tag2_errordata.setValue(math.ceil((idx + 1) * 100 / len(data)))
                if not checkLine(line, idx):
                    self.textEdit_tag2_data.append('## ' + line)
                else:
                    self.textEdit_tag2_data.append(line)
        else:
            checkTemplateTxt(data)
        # 写入错误数据
        for errorData in cleanTagState.mErrorData:
            self.listWidget_tag2_errorData.addItem(errorData[0])
        for entity in cleanTagState.mSkillDict[skillState.mSkill][skillState.mSkillDict[skillState.mSkill]['ner'][0]]:
            self.textBrowser_tag2_entity.append(entity)
        self.toolButton_tag2_checkData.setIcon(self.iconTrans)

    def errorItemClicked(self, idx):
        if idx < 0:
            return
        # 移动光标
        self.textEdit_tag2_data.moveCursor(QTextCursor.End)
        for i in range(len(cleanTagState.mData) - 1 - cleanTagState.mErrorData[idx][1]):
            self.textEdit_tag2_data.moveCursor(QTextCursor.Up)

    def skillItemClicked(self, item):
        self.textBrowser_tag2_entity.clear()
        for entity in cleanTagState.mSkillDict[skillState.mSkill][item.text()]:
            self.textBrowser_tag2_entity.append(entity)

    '''颜文字清洗'''

    def openEntityData(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开数据集txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.toolButton_tag3_saveEntityData.setEnabled(True)
            cleanEntityEmoji.mDataPath = dataOriPath
            self.label_tag3_EntityData.setText('实体库数据路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                data = fData.readlines()
            if data is not None:
                self.textEdit_tag3_entityData.clear()
                self.progressBar_tag3_entityDataPreview.setValue(0)
                if len(data) == 0:
                    QMessageBox.warning(self, '数据集为空', '请检查数据集', QMessageBox.Yes)
                    self.toolButton_tag3_emojiEntity2Top.setEnabled(False)
                    self.toolButton_tag3_emojiEntityUp.setEnabled(False)
                    self.toolButton_tag3_emojiEntityDown.setEnabled(False)
                    self.toolButton_tag3_emojiEntity2Bottom.setEnabled(False)
                else:
                    cleanEntityEmoji.mDataLength = len(data)
                    for idx, line in enumerate(data):
                        line = line.strip()
                        line = line.replace('## ', '')
                        self.progressBar_tag3_entityDataPreview.setValue(math.ceil((idx + 1) * 100 / len(data)))
                        if not checkEmoji(line, idx):
                            self.textEdit_tag3_entityData.append('## ' + line)
                        else:
                            self.textEdit_tag3_entityData.append(line)
                    self.toolButton_tag3_emojiEntity2Top.setEnabled(True)
                    self.toolButton_tag3_emojiEntityUp.setEnabled(True)
                    self.toolButton_tag3_emojiEntityDown.setEnabled(True)
                    self.toolButton_tag3_emojiEntity2Bottom.setEnabled(True)

    def saveEntityData(self):
        if cleanEntityEmoji.mDataPath != '':
            data = self.textEdit_tag3_entityData.toPlainText().split('\n')
            dataOriPath = cleanEntityEmoji.mDataPath
            with open(dataOriPath, mode='w', encoding='utf-8-sig') as fData:
                for line in data:
                    line = line.replace('## ', '') + '\n'
                    fData.write(line)
            QMessageBox.information(self, '保存', '数据集保存成功', QMessageBox.Yes)

    def topEntityData(self):
        # 移动光标
        if len(cleanEntityEmoji.mErrorIdxList)>0:
            cleanEntityEmoji.mErrorIdxListIdx = 0
            self.textEdit_tag3_entityData.moveCursor(QTextCursor.End)
            for i in range(
                    cleanEntityEmoji.mDataLength - 1 - cleanEntityEmoji.mErrorIdxList[cleanEntityEmoji.mErrorIdxListIdx]):
                self.textEdit_tag3_entityData.moveCursor(QTextCursor.Up)

    def bottomEntityData(self):
        # 移动光标
        if len(cleanEntityEmoji.mErrorIdxList) > 0:
            cleanEntityEmoji.mErrorIdxListIdx = len(cleanEntityEmoji.mErrorIdxList) - 1
            self.textEdit_tag3_entityData.moveCursor(QTextCursor.End)
            for i in range(
                    cleanEntityEmoji.mDataLength - 1 - cleanEntityEmoji.mErrorIdxList[cleanEntityEmoji.mErrorIdxListIdx]):
                self.textEdit_tag3_entityData.moveCursor(QTextCursor.Up)

    def upEntityData(self):
        # 移动光标
        if len(cleanEntityEmoji.mErrorIdxList) > 0:
            if cleanEntityEmoji.mErrorIdxListIdx > 0:
                cleanEntityEmoji.mErrorIdxListIdx -= 1
                self.textEdit_tag3_entityData.moveCursor(QTextCursor.End)
                for i in range(
                        cleanEntityEmoji.mDataLength - 1 - cleanEntityEmoji.mErrorIdxList[
                            cleanEntityEmoji.mErrorIdxListIdx]):
                    self.textEdit_tag3_entityData.moveCursor(QTextCursor.Up)

    def downEntityData(self):
        # 移动光标
        if len(cleanEntityEmoji.mErrorIdxList) > 0:
            if cleanEntityEmoji.mErrorIdxListIdx < len(cleanEntityEmoji.mErrorIdxList) - 1:
                cleanEntityEmoji.mErrorIdxListIdx += 1
                self.textEdit_tag3_entityData.moveCursor(QTextCursor.End)
                for i in range(
                        cleanEntityEmoji.mDataLength - 1 - cleanEntityEmoji.mErrorIdxList[
                            cleanEntityEmoji.mErrorIdxListIdx]):
                    self.textEdit_tag3_entityData.moveCursor(QTextCursor.Up)

    '''非实体词比对'''

    def openNoEntityTrainData(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开训练集txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_tag4_trainData.setText('训练集数据路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                data = fData.readlines()
            if data is not None:
                self.textBrowser_tag4_trainData.clear()
                self.progressBar_tag4_trainDataProgress.setValue(0)
                if len(data) == 0:
                    QMessageBox.warning(self, '数据集为空', '请检查数据集', QMessageBox.Yes)
                else:
                    for idx, line in enumerate(data):
                        self.progressBar_tag4_trainDataProgress.setValue(math.ceil((idx + 1) * 100 / len(data)))
                        self.textBrowser_tag4_trainData.append(line.strip())
                if self.textBrowser_tag4_trainData.toPlainText() != '' and self.textBrowser_tag4_testData.toPlainText() != '':
                    self.toolButton_tag4_addNoEntity.setEnabled(True)
                else:
                    self.toolButton_tag4_addNoEntity.setEnabled(False)
                self.toolButton_tag4_addNoEntity.setIcon(self.iconUntrans)

    def openNoEntityTestData(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开测试集txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_tag4_testData.setText('测试集数据路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                data = fData.readlines()
            if data is not None:
                self.textBrowser_tag4_testData.clear()
                self.progressBar_tag4_testDataProgress.setValue(0)
                if len(data) == 0:
                    QMessageBox.warning(self, '数据集为空', '请检查数据集', QMessageBox.Yes)
                else:
                    for idx, line in enumerate(data):
                        self.progressBar_tag4_testDataProgress.setValue(math.ceil((idx + 1) * 100 / len(data)))
                        self.textBrowser_tag4_testData.append(line.strip())
                if self.textBrowser_tag4_trainData.toPlainText() != '' and self.textBrowser_tag4_testData.toPlainText() != '':
                    self.toolButton_tag4_addNoEntity.setEnabled(True)
                else:
                    self.toolButton_tag4_addNoEntity.setEnabled(False)
                self.toolButton_tag4_addNoEntity.setIcon(self.iconUntrans)

    def checkNoEntity(self):
        self.textBrowser_tag4_noEntityData.clear()
        entityComp = re.compile(r'[[](.*?)[]]', re.S)
        labelComp = re.compile(r'[(](.*?)[)]', re.S)
        train_words = set()
        test_words = set()
        trainData = self.textBrowser_tag4_trainData.toPlainText().split('\n')
        testData = self.textBrowser_tag4_testData.toPlainText().split('\n')
        # 统计训练集
        for idx, trainLine in enumerate(trainData):
            self.progressBar_tag4_addNoEntity.setValue(math.ceil((idx + 1) * 100 / (len(trainData) + len(testData))))
            trainLine = trainLine.strip().lower()
            entityList = entityComp.findall(trainLine)
            labelList = labelComp.findall(trainLine)
            if len(entityList) != len(labelList):
                QMessageBox.warning(self, '请检查训练集', trainLine, QMessageBox.Yes)
                return
            for e, t in zip(entityList, labelList):
                e = '[' + e + ']'
                t = '(' + t + ')'
                trainLine = trainLine.replace(e, '').replace(t, '')
            if skillState.mLang not in ['cn', 'ja', 'ko', 'th']:
                trainWords = trainLine.split(' ')
            else:
                trainWords = regex.findall(r'\X', trainLine)
            for word in trainWords:
                if word != ' ' and word != '':
                    train_words.add(word)
        # 统计测试集
        for idx, testLine in enumerate(testData):
            self.progressBar_tag4_addNoEntity.setValue(
                math.ceil((idx + len(trainData)) * 100 / (len(trainData) + len(testData))))
            testLine = testLine.strip().lower()
            entityList = entityComp.findall(testLine)
            labelList = labelComp.findall(testLine)
            if len(entityList) != len(labelList):
                QMessageBox.warning(self, '请检查测试集', testLine, QMessageBox.Yes)
                return
            for e, t in zip(entityList, labelList):
                e = '[' + e + ']'
                t = '(' + t + ')'
                testLine = testLine.replace(e, '').replace(t, '')
            if skillState.mLang not in ['cn', 'ja', 'ko', 'th']:
                testWords = testLine.split(' ')
            else:
                testWords = regex.findall(r'\X', testLine)
            for word in testWords:
                if word != ' ' and word != '':
                    test_words.add(word)
        # 求测试集与训练集差集
        lostWords = test_words - train_words
        for lostWord in lostWords:
            self.textBrowser_tag4_noEntityData.append(lostWord)
        self.toolButton_tag4_addNoEntity.setIcon(self.iconTrans)

    '''训练集补充句式'''

    def openResult(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开result文件', filePathState.mLastPath, 'Excel Files (*.xlsx)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            if dataOriPath.split('/')[-1] != 'result.xlsx':
                QMessageBox.warning(self, '打开result文件错误', '文件名不为result.xlsx', QMessageBox.Yes)
                return
            self.label_tag5_openResultAddSen.setText('result文件路径：' + dataOriPath)
            self.textBrowser_tag5_resultAddSen.clear()
            self.progressBar_tag5_resultAddSenProgress.setValue(0)
            try:
                addSen.mResult = []
                openResult(dataOriPath)
                for idx, ner in enumerate(addSen.mResult):
                    nerCopy = copy.deepcopy(ner)
                    nerCopy.pop('idx')
                    self.textBrowser_tag5_resultAddSen.append(str(nerCopy))
                    self.progressBar_tag5_resultAddSenProgress.setValue(
                        math.ceil((idx + 1) * 100 / len(addSen.mResult)))
                self.toolButton_tag5_openTestDataAddSen.setEnabled(True)
                self.toolButton_tag5_createSen.setEnabled(False)
                self.toolButton_tag5_createSen.setIcon(self.iconUntrans)
                self.toolButton_tag5_saveTrainDataAddSen.setEnabled(False)
                self.toolButton_tag5_addSen.setEnabled(False)
                self.toolButton_tag5_addSen.setIcon(self.iconUntrans)
            except:
                QMessageBox.warning(self, '打开result文件错误', 'result.xlsx格式错误', QMessageBox.Yes)

    def openTestData(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开测试集txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_tag5_openTestDataAddSen.setText('测试集数据路径：' + dataOriPath)
            self.textBrowser_tag5_testDataAddSen.clear()
            self.progressBar_tag5_testDataAddSenProgress.setValue(0)
            try:
                addSen.mTest = []
                openTest(dataOriPath)
                for i in range(len(addSen.mResult)):
                    self.textBrowser_tag5_testDataAddSen.append(str(addSen.mTest[addSen.mResult[i]['idx']]))
                    self.progressBar_tag5_testDataAddSenProgress.setValue(
                        math.ceil((i + 1) * 100 / len(addSen.mResult)))
                if len(addSen.mTest) != 0 and len(addSen.mResult) != 0:
                    self.toolButton_tag5_createSen.setEnabled(True)
                else:
                    self.toolButton_tag5_createSen.setEnabled(False)
                self.toolButton_tag5_createSen.setIcon(self.iconUntrans)
                self.toolButton_tag5_saveTrainDataAddSen.setEnabled(False)
                self.toolButton_tag5_addSen.setEnabled(False)
                self.toolButton_tag5_addSen.setIcon(self.iconUntrans)
            except:
                QMessageBox.warning(self, '打开测试集文件错误', '测试集格式错误', QMessageBox.Yes)

    def openTrainDataOri(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开训练集txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_tag5_trainDataOri.setText('原训练集路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                data = fData.readlines()
            if data is not None:
                addSen.mTrainPath=dataOriPath
                self.textBrowser_tag5_trainDataOri.clear()
                self.progressBar_tag5_trainDataProgress.setValue(0)
                if len(data) == 0:
                    QMessageBox.warning(self, '数据集为空', '请检查数据集', QMessageBox.Yes)
                else:
                    addSen.mTrain = []
                    for idx, line in enumerate(data):
                        self.progressBar_tag5_trainDataProgress.setValue(math.ceil((idx + 1) * 100 / len(data)))
                        self.textBrowser_tag5_trainDataOri.append(line.strip())
                        addSen.mTrain.append(line.strip())
                    if len(addSen.mTrain) != 0 and len(addSen.mSentAdd) != 0:
                        self.toolButton_tag5_addSen.setEnabled(True)
                    else:
                        self.toolButton_tag5_addSen.setEnabled(False)
                    self.toolButton_tag5_addSen.setIcon(self.iconUntrans)

    def createSen(self):
        addSen.mSentAdd = []
        self.textBrowser_tag5_addSen.clear()
        createLostSen()
        for line in addSen.mSentAdd:
            self.textBrowser_tag5_addSen.append(line)
        self.toolButton_tag5_openTestDataAddSen.setEnabled(False)
        self.toolButton_tag5_createSen.setIcon(self.iconTrans)
        self.toolButton_tag5_saveTrainDataAddSen.setEnabled(False)
        if len(addSen.mTrain) != 0 and len(addSen.mSentAdd) != 0:
            self.toolButton_tag5_addSen.setEnabled(True)
        else:
            self.toolButton_tag5_addSen.setEnabled(False)
        self.toolButton_tag5_addSen.setIcon(self.iconUntrans)

    def addSen(self):
        addSen.mTrainAddSen = []
        self.textBrowser_tag5_trainDataAddSen.clear()
        addLostSen()
        trainDataAdded = addSen.mTrain + addSen.mTrainAddSen
        for line in trainDataAdded:
            self.textBrowser_tag5_trainDataAddSen.append(line)
        self.toolButton_tag5_openTestDataAddSen.setEnabled(False)
        self.toolButton_tag5_createSen.setIcon(self.iconTrans)
        self.toolButton_tag5_createSen.setEnabled(False)
        self.toolButton_tag5_addSen.setIcon(self.iconTrans)
        if len(trainDataAdded) != 0:
            self.toolButton_tag5_saveTrainDataAddSen.setEnabled(True)
        else:
            self.toolButton_tag5_saveTrainDataAddSen.setEnabled(False)

    def saveTrainDataAddSen(self):
        trainAddSenPath=os.path.splitext(addSen.mTrainPath)[0]+'_add_sentence'+os.path.splitext(addSen.mTrainPath)[1]
        dataOriPath = QFileDialog.getSaveFileName(self, '保存补充句式的训练集txt', trainAddSenPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            trainDataAdded = addSen.mTrain + addSen.mTrainAddSen
            with open(dataOriPath, mode='w', encoding='utf-8-sig') as fData:
                for line in trainDataAdded:
                    fData.write(line+'\n')
            QMessageBox.information(self, '保存', '补充句式的训练集保存成功', QMessageBox.Yes)

    '''翻译方案可视化'''
    def openTestDataTrans(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开测试集txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_tab6_testData.setText('测试集路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                data = fData.readlines()
                if data is not None:
                    self.textEdit_tab6_testData.clear()
                    self.progressBar_tab6_testData.setValue(0)
                    if len(data) == 0:
                        QMessageBox.warning(self, '数据集为空', '请检查数据集', QMessageBox.Yes)
                    else:
                        for idx, line in enumerate(data):
                            line = line.strip()
                            self.progressBar_tab6_testData.setValue(math.ceil((idx + 1) * 100 / len(data)))
                            self.textEdit_tab6_testData.append(line)

    def testDataChangedTrans(self):
        testData=self.textEdit_tab6_testData.toPlainText().split('\n')
        transRoute.mOriIntent=[]
        transRoute.mOriEntity=[]
        transRoute.mOriData=[]
        entComp = re.compile(r'[[](.*?)[]]', re.S)
        labelComp = re.compile(r'[(](.*?)[)]', re.S)
        for line in testData:
            data = line.strip().split('\t')
            if len(data) == 2:
                transRoute.mOriIntent.append(data[1])
                nerLine=' '.join(data[0].split())
                entList = re.findall(entComp, nerLine)
                labelList = re.findall(labelComp, nerLine)
                NERDict={}
                if len(labelList)!=len(entList):
                    continue
                for i in range(len(entList)):
                    if labelList[i] not in NERDict:
                        NERDict[labelList[i]] = {entList[i].lower()}
                    else:
                        NERDict[labelList[i]].add(entList[i].lower())
                transRoute.mOriEntity.append(NERDict)
                nerLine = nerLine.replace('[', '').replace(']', '')
                for i in range(len(entList)):
                    nerLine = nerLine.replace('(' + str(labelList[i]) + ')', '')
                transRoute.mOriData.append(nerLine)
            else:
                self.toolButton_tab6_getNLU.setEnabled(False)
                self.toolButton_tab6_tans.setEnabled(False)
                if len(transRoute.mTransResult) != 0:
                    self.toolButton_tab6_mapping1.setEnabled(True)
                else:
                    self.toolButton_tab6_mapping1.setEnabled(False)
                self.toolButton_tab6_cnNlu.setEnabled(False)
                self.toolButton_tab6_antiTrans_ner.setEnabled(False)
                self.toolButton_tab6_agreementMap_ner.setEnabled(False)
                self.toolButton_tab6_transCorrect.setEnabled(False)
                self.toolButton_tab6_agreementMap_intent.setEnabled(False)
                self.toolButton_tab6_nerCompare.setEnabled(False)
                self.toolButton_tab6_intentCompare.setEnabled(False)
                self.toolButton_tab6_ner2standard.setEnabled(False)
                return
        self.toolButton_tab6_getNLU.setEnabled(True)
        self.toolButton_tab6_tans.setEnabled(False)
        self.toolButton_tab6_mapping1.setEnabled(False)
        self.toolButton_tab6_cnNlu.setEnabled(False)
        self.toolButton_tab6_antiTrans_ner.setEnabled(False)
        self.toolButton_tab6_agreementMap_ner.setEnabled(False)
        self.toolButton_tab6_transCorrect.setEnabled(False)
        self.toolButton_tab6_agreementMap_intent.setEnabled(False)
        self.toolButton_tab6_nerCompare.setEnabled(False)
        self.toolButton_tab6_intentCompare.setEnabled(False)
        self.toolButton_tab6_ner2standard.setEnabled(False)

    def getOriNLUTrans(self):
        self.progressBar_tab6_oriNlu.setValue(0)
        self.textBrowser_tab6_noLabel.clear()
        self.textBrowser_tab6_oriEntity.clear()
        self.textBrowser_tab6_oriIntent.clear()
        self.textBrowser_tab6_nerOri.clear()
        self.textBrowser_tab6_intentOri.clear()
        if len(transRoute.mOriData) > 0:
            for idx in range(len(transRoute.mOriData)):
                self.progressBar_tab6_oriNlu.setValue(math.ceil((idx + 1) * 100 / len(transRoute.mOriData)))
                self.textBrowser_tab6_noLabel.append(transRoute.mOriData[idx])
                self.textBrowser_tab6_oriEntity.append(str(transRoute.mOriEntity[idx]))
                self.textBrowser_tab6_oriIntent.append(transRoute.mOriIntent[idx])
                self.textBrowser_tab6_nerOri.append(str(transRoute.mOriEntity[idx]))
                self.textBrowser_tab6_intentOri.append(transRoute.mOriIntent[idx])
            # self.toolButton_tab6_getNLU.setEnabled(True)
            self.toolButton_tab6_tans.setEnabled(True)
            self.toolButton_tab6_mapping1.setEnabled(False)
            self.toolButton_tab6_cnNlu.setEnabled(False)
            self.toolButton_tab6_antiTrans_ner.setEnabled(False)
            self.toolButton_tab6_agreementMap_ner.setEnabled(False)
            self.toolButton_tab6_transCorrect.setEnabled(False)
            self.toolButton_tab6_agreementMap_intent.setEnabled(False)
            self.toolButton_tab6_nerCompare.setEnabled(False)
            self.toolButton_tab6_intentCompare.setEnabled(False)
            self.toolButton_tab6_ner2standard.setEnabled(False)

    def multi2cnTrans(self):
        self.progressBar_tab6_transResult.setValue(0)
        self.textBrowser_tab6_transResult.clear()
        transRoute.mTransResult=[]
        for idx in trange(len(transRoute.mOriData)):
            self.progressBar_tab6_transResult.setValue(math.ceil((idx + 1) * 100 / len(transRoute.mOriData)))
            res=trans(transRoute.mOriData[idx],skillState.mLang,'cn')
            self.textBrowser_tab6_transResult.append(res)
            transRoute.mTransResult.append(res)
        # self.toolButton_tab6_getNLU.setEnabled(True)
        # self.toolButton_tab6_tans.setEnabled(True)
        self.toolButton_tab6_mapping1.setEnabled(True)
        self.toolButton_tab6_cnNlu.setEnabled(False)
        self.toolButton_tab6_antiTrans_ner.setEnabled(False)
        self.toolButton_tab6_agreementMap_ner.setEnabled(False)
        self.toolButton_tab6_transCorrect.setEnabled(False)
        self.toolButton_tab6_agreementMap_intent.setEnabled(False)
        self.toolButton_tab6_nerCompare.setEnabled(False)
        self.toolButton_tab6_intentCompare.setEnabled(False)
        self.toolButton_tab6_ner2standard.setEnabled(False)

    def openMapping1Trans(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开映射文件1，txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_tab6_mapping1.setText('映射文件1路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                self.textEdit_tab6_mapping1.clear()
                self.progressBar_tab6_mapping1.setValue(0)
                data = fData.readlines()
                if len(data)>0:
                    for idx,line in enumerate(data):
                        line=line.strip()
                        self.textEdit_tab6_mapping1.append(line)
                        self.progressBar_tab6_mapping1.setValue(math.ceil((idx + 1) * 100 / len(data)))

    def mapping1ChangedTrans(self):
        mapping1Data=self.textEdit_tab6_mapping1.toPlainText().split('\n')
        transRoute.mResMappingFirst={}
        for line in mapping1Data:
            line=line.strip()
            if line == '':
                continue
            data = line.split('\t')
            if len(data) == 2:
                key, value = line.split('\t')
            elif len(data) == 3:
                key, value, flag = line.split('\t')
            else:
                # self.toolButton_tab6_getNLU.setEnabled(True)
                # self.toolButton_tab6_tans.setEnabled(True)
                self.toolButton_tab6_mapping1.setEnabled(False)
                self.toolButton_tab6_cnNlu.setEnabled(False)
                self.toolButton_tab6_antiTrans_ner.setEnabled(False)
                self.toolButton_tab6_agreementMap_ner.setEnabled(False)
                self.toolButton_tab6_transCorrect.setEnabled(False)
                self.toolButton_tab6_agreementMap_intent.setEnabled(False)
                self.toolButton_tab6_nerCompare.setEnabled(False)
                self.toolButton_tab6_intentCompare.setEnabled(False)
                self.toolButton_tab6_ner2standard.setEnabled(False)
                return
            if key not in transRoute.mResMappingFirst:
                transRoute.mResMappingFirst[key] = value
            else:
                # self.toolButton_tab6_getNLU.setEnabled(True)
                # self.toolButton_tab6_tans.setEnabled(True)
                self.toolButton_tab6_mapping1.setEnabled(False)
                self.toolButton_tab6_cnNlu.setEnabled(False)
                self.toolButton_tab6_antiTrans_ner.setEnabled(False)
                self.toolButton_tab6_agreementMap_ner.setEnabled(False)
                self.toolButton_tab6_transCorrect.setEnabled(False)
                self.toolButton_tab6_agreementMap_intent.setEnabled(False)
                self.toolButton_tab6_nerCompare.setEnabled(False)
                self.toolButton_tab6_intentCompare.setEnabled(False)
                self.toolButton_tab6_ner2standard.setEnabled(False)
                return
        # self.toolButton_tab6_getNLU.setEnabled(True)
        # self.toolButton_tab6_tans.setEnabled(True)
        if len(transRoute.mTransResult) != 0:
            self.toolButton_tab6_mapping1.setEnabled(True)
        else:
            self.toolButton_tab6_mapping1.setEnabled(False)
        self.toolButton_tab6_cnNlu.setEnabled(False)
        self.toolButton_tab6_antiTrans_ner.setEnabled(False)
        self.toolButton_tab6_agreementMap_ner.setEnabled(False)
        self.toolButton_tab6_transCorrect.setEnabled(False)
        self.toolButton_tab6_agreementMap_intent.setEnabled(False)
        self.toolButton_tab6_nerCompare.setEnabled(False)
        self.toolButton_tab6_intentCompare.setEnabled(False)
        self.toolButton_tab6_ner2standard.setEnabled(False)

    def mapping1Trans(self):
        self.progressBar_tab6_cnTransMapping1Result.setValue(0)
        self.textBrowser_tab6_mapping1Result.clear()
        transRoute.mTransMapping1Result = []
        if len(transRoute.mTransResult)>0:
            for idx,line in enumerate(transRoute.mTransResult):
                line = line.strip()
                lineMapping1=standard_sent(line,transRoute.mResMappingFirst)
                transRoute.mTransMapping1Result.append(lineMapping1)
                self.textBrowser_tab6_mapping1Result.append(lineMapping1)
                self.progressBar_tab6_cnTransMapping1Result.setValue(math.ceil((idx + 1) * 100 / len(transRoute.mTransResult)))
        # self.toolButton_tab6_getNLU.setEnabled(True)
        # self.toolButton_tab6_tans.setEnabled(True)
        # if len(transRoute.mTransResult) != 0:
        #     self.toolButton_tab6_mapping1.setEnabled(True)
        # else:
        #     self.toolButton_tab6_mapping1.setEnabled(False)
        self.toolButton_tab6_cnNlu.setEnabled(True)
        self.toolButton_tab6_antiTrans_ner.setEnabled(False)
        self.toolButton_tab6_agreementMap_ner.setEnabled(False)
        self.toolButton_tab6_transCorrect.setEnabled(False)
        self.toolButton_tab6_agreementMap_intent.setEnabled(False)
        self.toolButton_tab6_nerCompare.setEnabled(False)
        self.toolButton_tab6_intentCompare.setEnabled(False)
        self.toolButton_tab6_ner2standard.setEnabled(False)

    def cnNluTrans(self):
        self.progressBar_tab6_cnNlu.setValue(0)
        self.textBrowser_tab6_cnEntity.clear()
        self.textBrowser_tab6_cnIntent.clear()
        transRoute.mTransMapping1Ner=[]
        transRoute.mTransMapping1Intent=[]
        for idx in range(len(transRoute.mTransMapping1Result)):
            self.progressBar_tab6_cnNlu.setValue(math.ceil((idx + 1) * 100 / len(transRoute.mTransMapping1Result)))
            ner,intent,url=getCnNlu(transRoute.mTransMapping1Result[idx],idx)
            time.sleep(0.01)
            slotCN={}
            for slotCNname in ner:
                if slotCNname not in slotCN:
                    slotCN[slotCNname] = {ner[slotCNname]}
                else:
                    slotCN[slotCNname].add(ner[slotCNname])
            transRoute.mTransMapping1Ner.append(slotCN)
            transRoute.mTransMapping1Intent.append(intent)
            self.textBrowser_tab6_cnEntity.append(str(slotCN))
            self.textBrowser_tab6_cnIntent.append(str(intent))
        # self.toolButton_tab6_getNLU.setEnabled(True)
        # self.toolButton_tab6_tans.setEnabled(True)
        # if len(transRoute.mTransResult) != 0:
        #     self.toolButton_tab6_mapping1.setEnabled(True)
        # else:
        #     self.toolButton_tab6_mapping1.setEnabled(False)
        # self.toolButton_tab6_cnNlu.setEnabled(True)
        self.toolButton_tab6_antiTrans_ner.setEnabled(True)
        self.toolButton_tab6_agreementMap_ner.setEnabled(False)
        self.toolButton_tab6_transCorrect.setEnabled(False)
        self.toolButton_tab6_agreementMap_intent.setEnabled(True)
        self.toolButton_tab6_nerCompare.setEnabled(False)
        self.toolButton_tab6_intentCompare.setEnabled(False)
        self.toolButton_tab6_ner2standard.setEnabled(False)

    def cn2multiTrans(self):
        self.progressBar_tab6_antiTransResult.setValue(0)
        self.textBrowser_tab6_antiTransResult.clear()
        transRoute.mTransMapping1Antitrans = []
        for idx in trange(len(transRoute.mTransMapping1Ner)):
            self.progressBar_tab6_antiTransResult.setValue(
                math.ceil((idx + 1) * 100 / len(transRoute.mTransMapping1Ner)))
            if transRoute.mTransMapping1Ner[idx]=='数据据识':
                transRoute.mTransMapping1Antitrans.append('数据据识')
                continue
            slots=transRoute.mTransMapping1Ner[idx]
            slotsMt = {}
            for slotCNname in slots:
                slotMtName=slotCNname
                if slotMtName not in slotsMt:
                    slotsMt[slotMtName]=set()
                    for slotValue in slots[slotCNname]:
                        slotMtValueTrans = trans(slotValue, 'cn', skillState.mLang).lower()
                        slotMtValueTrans = slotMtValueTrans.strip()
                        if slotMtValueTrans[-1] == '.':
                            slotMtValueTrans = slotMtValueTrans[:-1]
                        slotMtValueTransCorrect = slotMtValueTrans.lower()
                        slotsMt[slotMtName].add(slotMtValueTransCorrect)
                else:
                    for slotValue in slots[slotCNname]:
                        slotMtValueTrans = trans(slotValue, 'cn', skillState.mLang).lower()
                        if slotMtValueTrans[-1] == '.':
                            slotMtValueTrans = slotMtValueTrans[:-1]
                        slotMtValueTransCorrect = slotMtValueTrans.lower()
                        slotsMt[slotMtName].add(slotMtValueTransCorrect)
            self.textBrowser_tab6_antiTransResult.append(str(slotsMt))
            transRoute.mTransMapping1Antitrans.append(slotsMt)
        # self.toolButton_tab6_getNLU.setEnabled(True)
        # self.toolButton_tab6_tans.setEnabled(True)
        # if len(transRoute.mTransResult) != 0:
        #     self.toolButton_tab6_mapping1.setEnabled(True)
        # else:
        #     self.toolButton_tab6_mapping1.setEnabled(False)
        # self.toolButton_tab6_cnNlu.setEnabled(True)
        # self.toolButton_tab6_antiTrans_ner.setEnabled(True)
        self.toolButton_tab6_agreementMap_ner.setEnabled(True)
        self.toolButton_tab6_transCorrect.setEnabled(False)
        # self.toolButton_tab6_agreementMap_intent.setEnabled(False)
        self.toolButton_tab6_nerCompare.setEnabled(False)
        # self.toolButton_tab6_intentCompare.setEnabled(False)
        self.toolButton_tab6_ner2standard.setEnabled(False)

    def agreementMapNerTrans(self):
        self.progressBar_tab6_agreementMap_ner.setValue(0)
        self.textBrowser_tab6_agreementMap_ner.clear()
        transRoute.mTransMapping1AntitransAgreement = []
        slotNameMapDict=slotNameMap(skillState.mSkill)
        for idx in range(len(transRoute.mTransMapping1Antitrans)):
            self.progressBar_tab6_agreementMap_ner.setValue(
                math.ceil((idx + 1) * 100 / len(transRoute.mTransMapping1Ner)))
            if transRoute.mTransMapping1Antitrans[idx]=='数据据识':
                transRoute.mTransMapping1AntitransAgreement.append('数据据识')
                continue
            slots = transRoute.mTransMapping1Antitrans[idx]
            slotsMt = {}
            for slotCNname in slots:
                slotMtName = slotNameMapDict[slotCNname]
                slotsMt[slotMtName]=slots[slotCNname]
            self.textBrowser_tab6_agreementMap_ner.append(str(slotsMt))
            transRoute.mTransMapping1AntitransAgreement.append(slotsMt)
        # self.toolButton_tab6_getNLU.setEnabled(True)
        # self.toolButton_tab6_tans.setEnabled(True)
        # if len(transRoute.mTransResult) != 0:
        #     self.toolButton_tab6_mapping1.setEnabled(True)
        # else:
        #     self.toolButton_tab6_mapping1.setEnabled(False)
        # self.toolButton_tab6_cnNlu.setEnabled(True)
        # self.toolButton_tab6_antiTrans_ner.setEnabled(True)
        # self.toolButton_tab6_agreementMap_ner.setEnabled(True)
        self.toolButton_tab6_transCorrect.setEnabled(True)
        # self.toolButton_tab6_agreementMap_intent.setEnabled(False)
        self.toolButton_tab6_nerCompare.setEnabled(False)
        # self.toolButton_tab6_intentCompare.setEnabled(False)
        self.toolButton_tab6_ner2standard.setEnabled(False)

    def openMapping2Trans(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开映射文件2，txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_tab6_mapping2.setText('映射文件2路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                self.textEdit_tab6_mapping2.clear()
                self.progressBar_tab6_mapping2.setValue(0)
                data = fData.readlines()
                if len(data) > 0:
                    for idx, line in enumerate(data):
                        line = line.strip()
                        self.textEdit_tab6_mapping2.append(line)
                        self.progressBar_tab6_mapping2.setValue(math.ceil((idx + 1) * 100 / len(data)))

    def mapping2ChangedTrans(self):
        mapping2Data=self.textEdit_tab6_mapping2.toPlainText().split('\n')
        transRoute.mResMappingSecond={}
        for line in mapping2Data:
            line=line.strip()
            if line == '':
                continue
            data = line.split('\t')
            if len(data) == 2:
                key, value = line.split('\t')
            elif len(data) == 3:
                key, value, flag = line.split('\t')
            else:
                # self.toolButton_tab6_getNLU.setEnabled(True)
                # self.toolButton_tab6_tans.setEnabled(True)
                # if len(transRoute.mTransResult) != 0:
                #     self.toolButton_tab6_mapping1.setEnabled(True)
                # else:
                #     self.toolButton_tab6_mapping1.setEnabled(False)
                # self.toolButton_tab6_cnNlu.setEnabled(True)
                # self.toolButton_tab6_antiTrans_ner.setEnabled(True)
                # self.toolButton_tab6_agreementMap_ner.setEnabled(True)
                self.toolButton_tab6_transCorrect.setEnabled(False)
                # self.toolButton_tab6_agreementMap_intent.setEnabled(False)
                self.toolButton_tab6_nerCompare.setEnabled(False)
                # self.toolButton_tab6_intentCompare.setEnabled(False)
                self.toolButton_tab6_ner2standard.setEnabled(False)
                return
            if key not in transRoute.mResMappingSecond:
                transRoute.mResMappingSecond[key] = value
            else:
                # self.toolButton_tab6_getNLU.setEnabled(True)
                # self.toolButton_tab6_tans.setEnabled(True)
                # if len(transRoute.mTransResult) != 0:
                #     self.toolButton_tab6_mapping1.setEnabled(True)
                # else:
                #     self.toolButton_tab6_mapping1.setEnabled(False)
                # self.toolButton_tab6_cnNlu.setEnabled(True)
                # self.toolButton_tab6_antiTrans_ner.setEnabled(True)
                # self.toolButton_tab6_agreementMap_ner.setEnabled(True)
                self.toolButton_tab6_transCorrect.setEnabled(False)
                # self.toolButton_tab6_agreementMap_intent.setEnabled(False)
                self.toolButton_tab6_nerCompare.setEnabled(False)
                # self.toolButton_tab6_intentCompare.setEnabled(False)
                self.toolButton_tab6_ner2standard.setEnabled(False)
                return
        # self.toolButton_tab6_getNLU.setEnabled(True)
        # self.toolButton_tab6_tans.setEnabled(True)
        # if len(transRoute.mTransResult) != 0:
        #     self.toolButton_tab6_mapping1.setEnabled(True)
        # else:
        #     self.toolButton_tab6_mapping1.setEnabled(False)
        # self.toolButton_tab6_cnNlu.setEnabled(True)
        # self.toolButton_tab6_antiTrans_ner.setEnabled(True)
        # self.toolButton_tab6_agreementMap_ner.setEnabled(True)
        if len(transRoute.mTransMapping1AntitransAgreement)!=0:
            self.toolButton_tab6_transCorrect.setEnabled(True)
        else:
            self.toolButton_tab6_transCorrect.setEnabled(False)
        # self.toolButton_tab6_agreementMap_intent.setEnabled(True)
        self.toolButton_tab6_nerCompare.setEnabled(False)
        # self.toolButton_tab6_intentCompare.setEnabled(False)
        self.toolButton_tab6_ner2standard.setEnabled(False)

    def mapping2Trans(self):
        self.progressBar_tab6_transCorrectResult.setValue(0)
        self.textBrowser_tab6_transCorrectResult.clear()
        self.textBrowser_tab6_nerTraned.clear()
        transRoute.mTransMapping1AntitransAgreementMapping2 = []
        if len(transRoute.mTransMapping1AntitransAgreement) > 0:
            for idx in range(len(transRoute.mTransMapping1AntitransAgreement)):
                self.progressBar_tab6_transCorrectResult.setValue(
                    math.ceil((idx + 1) * 100 / len(transRoute.mTransMapping1AntitransAgreement)))
                if transRoute.mTransMapping1AntitransAgreement[idx] == '数据据识':
                    transRoute.mTransMapping1AntitransAgreementMapping2.append('数据据识')
                    continue
                slots = transRoute.mTransMapping1AntitransAgreement[idx]
                slotsMt = {}
                for slotMtName in slots:
                    if slotMtName not in slotsMt:
                        slotsMt[slotMtName] = set()
                        for slotValue in slots[slotMtName]:
                            if slotValue in transRoute.mResMappingSecond:
                                lineCorrect = transRoute.mResMappingSecond[slotValue]
                            else:
                                lineCorrect=slotValue
                            slotsMt[slotMtName].add(lineCorrect.lower())
                    else:
                        for slotValue in slots[slotMtName]:
                            if slotValue in transRoute.mResMappingSecond:
                                lineCorrect = transRoute.mResMappingSecond[slotValue]
                            else:
                                lineCorrect = slotValue
                            slotsMt[slotMtName].add(lineCorrect.lower())
                transRoute.mTransMapping1AntitransAgreementMapping2.append(slotsMt)
                self.textBrowser_tab6_transCorrectResult.append(str(slotsMt))
                self.textBrowser_tab6_nerTraned.append(str(slotsMt))
            # self.toolButton_tab6_getNLU.setEnabled(True)
            # self.toolButton_tab6_tans.setEnabled(True)
            # if len(transRoute.mTransResult) != 0:
            #     self.toolButton_tab6_mapping1.setEnabled(True)
            # else:
            #     self.toolButton_tab6_mapping1.setEnabled(False)
            # self.toolButton_tab6_cnNlu.setEnabled(True)
            # self.toolButton_tab6_antiTrans_ner.setEnabled(True)
            # self.toolButton_tab6_agreementMap_ner.setEnabled(True)
            # if len(transRoute.mTransMapping1AntitransAgreement) != 0:
            #     self.toolButton_tab6_transCorrect.setEnabled(True)
            # else:
            #     self.toolButton_tab6_transCorrect.setEnabled(False)
            # self.toolButton_tab6_agreementMap_intent.setEnabled(True)
            self.toolButton_tab6_ner2standard.setEnabled(True)
            self.toolButton_tab6_nerCompare.setEnabled(False)
            # self.toolButton_tab6_intentCompare.setEnabled(False)

    def openMapping3Trans(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开映射文件3，txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_tab6_mapping3.setText('映射文件3路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                self.textEdit_tab6_mapping3.clear()
                self.progressBar_tab6_mapping3.setValue(0)
                data = fData.readlines()
                if len(data) > 0:
                    for idx, line in enumerate(data):
                        line = line.strip()
                        self.textEdit_tab6_mapping3.append(line)
                        self.progressBar_tab6_mapping3.setValue(math.ceil((idx + 1) * 100 / len(data)))

    def mapping3ChangedTrans(self):
        mapping3Data=self.textEdit_tab6_mapping3.toPlainText().split('\n')
        transRoute.mResMappingThird={}
        for line in mapping3Data:
            line=line.strip()
            if line == '':
                continue
            data = line.split('\t')
            if len(data) == 2:
                transword, oriwordLine = line.strip().split('\t')
            elif len(data) == 3:
                transword, oriwordLine, flag = line.strip().split('\t')
            else:
                self.toolButton_tab6_ner2standard.setEnabled(False)
                self.toolButton_tab6_nerCompare.setEnabled(False)
                return
            oriwordList = oriwordLine.split('@')
            for oriword in oriwordList:
                if oriword not in transRoute.mResMappingThird:
                    transRoute.mResMappingThird[oriword.lower()] = transword.lower()
                else:
                    self.toolButton_tab6_ner2standard.setEnabled(False)
                    self.toolButton_tab6_nerCompare.setEnabled(False)
                    return
        if len(transRoute.mTransMapping1AntitransAgreementMapping2)!=0 and len(transRoute.mTransMapping1Ner)!=0:
            self.toolButton_tab6_ner2standard.setEnabled(True)
        else:
            self.toolButton_tab6_ner2standard.setEnabled(False)
        self.toolButton_tab6_nerCompare.setEnabled(False)

    def ner2standardTrans(self):
        self.textBrowser_tab6_nerTraned2standard.clear()
        self.textBrowser_tab6_nerOri2standard.clear()
        transRoute.mTransMapping1AntitransAgreementMapping2Mapping3 = []
        transRoute.mTransMapping1OriMapping3 = []
        for idx in range(len(transRoute.mTransMapping1AntitransAgreementMapping2)):
            # 翻译路线
            if transRoute.mTransMapping1AntitransAgreementMapping2[idx] == '数据据识':
                transRoute.mTransMapping1AntitransAgreementMapping2Mapping3.append('数据据识')
                continue
            transSlots=transRoute.mTransMapping1AntitransAgreementMapping2[idx]
            transStandardSlots = {}
            for slotName in transSlots:
                if slotName not in transStandardSlots:
                    transStandardSlots[slotName] = set()
                    for slotValue in transSlots[slotName]:
                        if slotValue in transRoute.mResMappingThird:
                            lineCorrect = transRoute.mResMappingThird[slotValue]
                        else:
                            lineCorrect=slotValue
                        transStandardSlots[slotName].add(lineCorrect.lower())
                else:
                    for slotValue in transSlots[slotName]:
                        if slotValue in transRoute.mResMappingThird:
                            lineCorrect = transRoute.mResMappingThird[slotValue]
                        else:
                            lineCorrect = slotValue
                        transStandardSlots[slotName].add(lineCorrect.lower())
            transRoute.mTransMapping1AntitransAgreementMapping2Mapping3.append(transStandardSlots)
            self.textBrowser_tab6_nerTraned2standard.append(str(transStandardSlots))
        for idx in range(len(transRoute.mOriEntity)):
            # 原文
            oriSlots = transRoute.mOriEntity[idx]
            oriStandardSlots = {}
            for slotName in oriSlots:
                if slotName not in oriStandardSlots:
                    oriStandardSlots[slotName] = set()
                    for slotValue in oriSlots[slotName]:
                        if slotValue in transRoute.mResMappingThird:
                            lineCorrect = transRoute.mResMappingThird[slotValue]
                        else:
                            lineCorrect = slotValue
                        oriStandardSlots[slotName].add(lineCorrect.lower())
                else:
                    for slotValue in oriSlots[slotName]:
                        if slotValue in transRoute.mResMappingThird:
                            lineCorrect = transRoute.mResMappingThird[slotValue]
                        else:
                            lineCorrect = slotValue
                        oriStandardSlots[slotName].add(lineCorrect.lower())
            transRoute.mTransMapping1OriMapping3.append(oriStandardSlots)
            self.textBrowser_tab6_nerOri2standard.append(str(oriStandardSlots))
        self.toolButton_tab6_nerCompare.setEnabled(True)

    def nerCompareTrans(self):
        self.textBrowser_tab6_nerCompared.clear()
        self.progressBar_tab6_nerCompared.setValue(0)
        for idx in range(len(transRoute.mTransMapping1AntitransAgreementMapping2Mapping3)):
            self.progressBar_tab6_nerCompared.setValue(
                math.ceil((idx + 1) * 100 / len(transRoute.mTransMapping1AntitransAgreementMapping2Mapping3)))
            if transRoute.mTransMapping1AntitransAgreementMapping2Mapping3[idx]=='数据据识':
                self.textBrowser_tab6_nerCompared.append('False')
                continue
            if transRoute.mTransMapping1AntitransAgreementMapping2Mapping3[idx]==transRoute.mTransMapping1OriMapping3[idx]:
                self.textBrowser_tab6_nerCompared.append('True')
            else:
                self.textBrowser_tab6_nerCompared.append('False')

    def agreementMapIntentTrans(self):
        self.progressBar_tab6_agreementTrans_intent.setValue(0)
        self.textBrowser_tab6_agreementTrans_intent.clear()
        self.textBrowser_tab6_intentTraned.clear()
        transRoute.mTransMapping1IntentAgreement = []
        for idx in range(len(transRoute.mTransMapping1Intent)):
            self.progressBar_tab6_agreementTrans_intent.setValue(
                math.ceil((idx + 1) * 100 / len(transRoute.mTransMapping1Antitrans)))
            intent=transRoute.mTransMapping1Intent[idx]
            if intent=='数据据识':
                transRoute.mTransMapping1IntentAgreement.append('数据据识')
            if skillState.mSkill in ['cmd', 'trans']:
                intentMt = intentNameMap(skillState.mSkill)[intent]
            else:
                intentMt = intent
            transRoute.mTransMapping1IntentAgreement.append(intentMt)
            self.textBrowser_tab6_agreementTrans_intent.append(intentMt)
            self.textBrowser_tab6_intentTraned.append(intentMt)
        self.toolButton_tab6_intentCompare.setEnabled(True)

    def intentCompareTrans(self):
        self.textBrowser_tab6_intentCompared.clear()
        self.progressBar_tab6_intentCompared.setValue(0)
        for idx in range(len(transRoute.mTransMapping1IntentAgreement)):
            self.progressBar_tab6_intentCompared.setValue(
                math.ceil((idx + 1) * 100 / len(transRoute.mTransMapping1IntentAgreement)))
            if transRoute.mTransMapping1IntentAgreement[idx]=='数据据识':
                self.textBrowser_tab6_nerCompared.append('False')
                continue
            if transRoute.mTransMapping1IntentAgreement[idx] == transRoute.mOriIntent[idx]:
                self.textBrowser_tab6_intentCompared.append('True')
            else:
                self.textBrowser_tab6_intentCompared.append('False')

    def ori2resExchangedTrans(self):
        transRoute.mMulti2CN=1-transRoute.mMulti2CN
        if transRoute.mMulti2CN == 1:
            self.label_tab8_oriLanguage.setText(skillState.mLangDict[skillState.mLang])
            self.label_tab8_resultLanguage.setText('中')
        else:
            self.label_tab8_oriLanguage.setText('中')
            self.label_tab8_resultLanguage.setText(skillState.mLangDict[skillState.mLang])

    def transSingalSenTrans(self):
        self.textBrowser_tab8_resultTransTest.clear()
        if self.lineEdit_tab8_oriTransTest.text()!='':
            line=self.lineEdit_tab8_oriTransTest.text().strip()
            if skillState.mLang=='cn':
                self.textBrowser_tab8_resultTransTest.append(line)
            else:
                if transRoute.mMulti2CN == 1:
                    res=trans(line,skillState.mLang,'cn')
                    self.textBrowser_tab8_resultTransTest.append(res)
                else:
                    res = trans(line, 'cn', skillState.mLang)
                    self.textBrowser_tab8_resultTransTest.append(res)

    def nluSingalSenTrans(self):
        self.textBrowser_tab8_cnNerTest.clear()
        self.textBrowser_tab8_cnIntentTest.clear()
        line=self.lineEdit_tab8_cnNluTest.text().strip()
        if line!='':
            line=self.lineEdit_tab8_cnNluTest.text().strip()
            if skillState.mSkill!='chat':
                ner, intent,url = getCnNlu(line, 0)
                self.textBrowser_tab8_cnNerTest.append(str(ner))
                self.textBrowser_tab8_cnIntentTest.append(str(intent))
            else:
                answer,url=getCnReply(line, 0)
                self.textBrowser_tab8_cnNerTest.append(str(answer))

    '''皮肤选择'''

    def skinSeriesClicked(self):
        idx=self.listWidget_skinSeries.currentIndex().row()
        if idx != self.skinSeriesLastIdx:
            self.skinSeriesLastIdx=idx
            self.skinNameLastIdx=0
            skin.mSeries=list(skin.mSeriesDict.keys())[idx]
            self.listWidget_skinName.clear()
            self.listWidget_skinName.addItems(skin.mSeriesDict[skin.mSeries])
            self.listWidget_skinName.setCurrentRow(0)
            skin.mName = skin.mSeriesDict[skin.mSeries][0]
            self.listWidget_song.clear()
            self.listWidget_song.addItems(skin.mNameDict[skin.mName]['name'])
            self.listWidget_song.setCurrentRow(0)
            self.skinImageLeft = QtGui.QPixmap(skin.mNameDict[skin.mName]['image'][0])
            self.skinImageRight = QtGui.QPixmap(skin.mNameDict[skin.mName]['image'][1])
            self.label_icon.setPixmap(
                self.skinImageLeft.scaled(self.label_icon.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))
            self.label_skinView.setPixmap(
                self.skinImageLeft.scaled(self.label_skinView.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))
            self.label_multiSkin.setPixmap(
                self.skinImageRight.scaled(self.label_multiSkin.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))
            if skin.mSeries=='默认':
                self.listWidget_song.setEnabled(False)
                self.toolButton_last.setEnabled(False)
                self.toolButton_play.setEnabled(False)
                self.toolButton_next.setEnabled(False)
                self.verticalSlider_voice.setEnabled(False)
                self.horizontalSlider_songProgress.setEnabled(False)
                self.toolButton_playMode.setEnabled(False)
                self.toolButton_mv.setEnabled(False)
                pygame.mixer.music.stop()
                self.timer.stop()
            else:
                self.listWidget_song.setEnabled(True)
                self.toolButton_last.setEnabled(True)
                self.toolButton_play.setEnabled(True)
                self.toolButton_next.setEnabled(True)
                self.verticalSlider_voice.setEnabled(True)
                self.horizontalSlider_songProgress.setEnabled(True)
                self.toolButton_playMode.setEnabled(True)
                self.toolButton_mv.setEnabled(True)
                '''音乐播放'''
                skin.mSongIdx = 0
                self.initSongState()
                self.playMusic()

    def skinNameClicked(self):
        idx = self.listWidget_skinName.currentIndex().row()
        if idx != self.skinNameLastIdx:
            self.skinNameLastIdx = idx
            skin.mName = skin.mSeriesDict[skin.mSeries][idx]
            self.listWidget_song.clear()
            self.listWidget_song.addItems(skin.mNameDict[skin.mName]['name'])
            self.listWidget_song.setCurrentRow(0)
            self.skinImageLeft = QtGui.QPixmap(skin.mNameDict[skin.mName]['image'][0])
            self.skinImageRight = QtGui.QPixmap(skin.mNameDict[skin.mName]['image'][1])
            self.label_icon.setPixmap(
                self.skinImageLeft.scaled(self.label_icon.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))
            self.label_skinView.setPixmap(
                self.skinImageLeft.scaled(self.label_skinView.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))
            self.label_multiSkin.setPixmap(
                self.skinImageRight.scaled(self.label_multiSkin.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation))
            skin.mSongIdx=0
            if skin.mSeries!='默认':
                self.initSongState()
                self.playMusic()
            else:
                pygame.mixer.music.stop()
                self.timer.stop()

    def songClicked(self):
        idx=self.listWidget_song.currentIndex().row()
        if idx!=self.songLastIdx:
            self.songLastIdx = idx
            skin.mSongIdx=idx
            self.listWidget_song.setCurrentRow(skin.mSongIdx)
            self.initSongState()
            self.playMusic()

    def lastSong(self):
        skin.mSongIdx = (skin.mSongIdx - 1) % len(skin.mNameDict[skin.mName]['song'])
        self.listWidget_song.setCurrentRow(skin.mSongIdx)
        self.initSongState()
        self.playMusic()

    def play2pauseSong(self):
        if pygame.mixer.music.get_busy():
            self.timer.stop()
            self.toolButton_play.setIcon(self.iconPlay)
            pygame.mixer.music.pause()
        else:
            self.timer.start(1000)
            self.toolButton_play.setIcon(self.iconPause)
            pygame.mixer.music.unpause()

    def nextSong(self):
        skin.mSongIdx = (skin.mSongIdx + 1) % len(skin.mNameDict[skin.mName]['song'])
        self.listWidget_song.setCurrentRow(skin.mSongIdx)
        self.initSongState()
        self.playMusic()

    def voiceSet(self,idx):
        skin.mVoice=float(idx/100)
        pygame.mixer.music.set_volume(skin.mVoice)

    def resource_path(self, relative_path):
        '''返回资源绝对路径。'''
        if hasattr(sys, '_MEIPASS'):
            # PyInstaller会创建临时文件夹temp
            # 并把路径存储在_MEIPASS中
            base_path = sys._MEIPASS
        else:
            base_path = os.path.abspath('.')
        return os.path.join(base_path, relative_path)

    def initSongState(self):
        songLength = math.ceil(pygame.mixer.Sound(self.zSource.open(skin.mNameDict[skin.mName]['song'][skin.mSongIdx] + '.mp3')).get_length())
        # songLength = math.ceil(pygame.mixer.Sound(skin.mNameDict[skin.mName]['song'][skin.mSongIdx] + '.mp3').get_length())
        skin.mSongLength = songLength
        songMinute = int(songLength // 60)
        songSecond = int(songLength - songMinute * 60)
        self.label_songWhole.setText('{:0>2d}'.format(songMinute) + ':' + '{:0>2d}'.format(songSecond))
        pygame.mixer.music.load(self.zSource.open(skin.mNameDict[skin.mName]['song'][skin.mSongIdx] + '.mp3', 'r'))
        # pygame.mixer.music.load(self.zSource.open(skin.mNameDict[skin.mName]['song'][skin.mSongIdx] + '.mp3'),'r')
        # pygame.mixer.music.load(self.resource_path(skin.mNameDict[skin.mName]['song'][skin.mSongIdx] + '.mp3'))
        self.horizontalSlider_songProgress.setValue(0)
        self.horizontalSlider_songProgress.setMaximum(songLength)
        self.label_songCurrent.setText('00:00')
        self.toolButton_play.setIcon(self.iconPause)
        self.timer.start(1000)

    def playMusic(self):
        pygame.mixer.music.play()
        clock = pygame.time.Clock()
        while skin.mRunning:
            clock.tick(60)
            for event in pygame.event.get():
                if event.type == MUSIC_ENDED:
                    if self.skinSeriesLastIdx!=0:
                        if skin.mPlayMode=='loop':
                            self.horizontalSlider_songProgress.setValue(0)
                            skin.mSongIdx=(skin.mSongIdx+1)%len(skin.mNameDict[skin.mName]['song'])
                            self.songLastIdx=skin.mSongIdx
                            self.listWidget_song.setCurrentRow(skin.mSongIdx)
                            self.initSongState()
                            pygame.mixer.music.play()
                        elif skin.mPlayMode=='random':
                            if len(skin.mNameDict[skin.mName]['song'])==1:
                                pass
                            else:
                                self.horizontalSlider_songProgress.setValue(0)
                                skin.mPlayed.add(skin.mSongIdx)
                                if len(skin.mPlayed)==len(skin.mNameDict[skin.mName]['song']):
                                    skin.mPlayed.clear()
                                selectList=list(set(range(0,len(skin.mNameDict[skin.mName]['song'])))-skin.mPlayed)
                                skin.mSongIdx=random.choice(selectList)
                                self.songLastIdx = skin.mSongIdx
                                self.listWidget_song.setCurrentRow(skin.mSongIdx)
                            self.initSongState()
                            pygame.mixer.music.play()
                        else:
                            self.initSongState()
                            pygame.mixer.music.play()

    def playMV(self):
        mvDlg = QDialog()
        mvWidget = QVideoWidget(mvDlg)
        mvWidget.setGeometry(0, 0, 480, 270)
        mvDlg.setWindowTitle(skin.mNameDict[skin.mName]['name'][skin.mSongIdx])
        mvDlg.setWindowModality(Qt.ApplicationModal)  # 当对话框显示时，主窗口的所有控件都不可用
        mvDlg.setFixedSize(mvWidget.size())
        player = QMediaPlayer()
        player.setVideoOutput(mvWidget)  # 视频输出的widget
        mvDoc=os.path.join(self.resource_path(''),'mvTemp')
        if not os.path.exists(mvDoc):
            os.makedirs(mvDoc)
        self.zSource.extract(skin.mNameDict[skin.mName]['song'][skin.mSongIdx] + '.wmv',mvDoc)
        player.setMedia(QMediaContent(QUrl.fromLocalFile(os.path.join(mvDoc,skin.mNameDict[skin.mName]['song'][skin.mSongIdx] + '.wmv'))))
        player.play()
        if pygame.mixer.music.get_busy():
            self.timer.stop()
            pygame.mixer.music.pause()
            mvDlg.exec()
            pygame.mixer.music.unpause()
            self.timer.start(1000)
        else:
            mvDlg.exec()
        if os.path.exists(mvDoc):
            shutil.rmtree(mvDoc)

    def playModeSet(self):
        if skin.mPlayMode=='loop':
            skin.mPlayMode = 'random'
            self.toolButton_playMode.setIcon(self.iconRandom)
        elif skin.mPlayMode == 'random':
            skin.mPlayMode = 'single'
            self.toolButton_playMode.setIcon(self.iconSingle)
        else:
            skin.mPlayMode = 'loop'
            self.toolButton_playMode.setIcon(self.iconLoop)

    def songProgressSet(self,idx):
        try:
            timeCurrent=idx
            songMinute = int(timeCurrent // 60)
            songSecond = int(timeCurrent - songMinute * 60)
            self.label_songCurrent.setText('{:0>2d}'.format(songMinute) + ':' + '{:0>2d}'.format(songSecond))
            pygame.mixer.music.set_pos(timeCurrent)
        except:
            # print('播放结束')
            pass

    def songAdvance(self):
        timeLastSecond=self.horizontalSlider_songProgress.value()
        timeCurrent=timeLastSecond+1
        songMinute = int(timeCurrent // 60)
        songSecond = int(timeCurrent - songMinute * 60)
        self.label_songCurrent.setText('{:0>2d}'.format(songMinute) + ':' + '{:0>2d}'.format(songSecond))
        self.horizontalSlider_songProgress.setValue(timeCurrent)


    '''翻译路线可视化2'''

    def startTransRoute(self):
        if skillState.mSkill=='chat':
            flagTestWellFormed=checkChat(self.textEdit_tab7_testData.toPlainText())
            flagMap1WellFormed = checkMap1(self.textEdit_tab7_mapping1.toPlainText())
            if not flagTestWellFormed == True:
                QMessageBox.warning(self, '请检查测试集', flagTestWellFormed, QMessageBox.Yes)
                return
            if not flagMap1WellFormed == True:
                QMessageBox.warning(self, '请检查映射表1', flagMap1WellFormed, QMessageBox.Yes)
                return
            ChatDialog = ChatDlg()
            ChatDialog.exec()
        else:
            flagTestWellFormed=checkTest(self.textEdit_tab7_testData.toPlainText())
            flagMap1WellFormed=checkMap1(self.textEdit_tab7_mapping1.toPlainText())
            flagMap2WellFormed = checkMap2(self.textEdit_tab7_mapping2.toPlainText())
            flagMap3WellFormed = checkMap3(self.textEdit_tab7_mapping3.toPlainText())
            if not flagTestWellFormed == True:
                QMessageBox.warning(self, '请检查测试集', flagTestWellFormed, QMessageBox.Yes)
                return
            if not flagMap1WellFormed == True:
                QMessageBox.warning(self, '请检查映射表1', flagMap1WellFormed, QMessageBox.Yes)
                return
            if not flagMap2WellFormed == True:
                QMessageBox.warning(self, '请检查映射表2', flagMap2WellFormed, QMessageBox.Yes)
                return
            if not flagMap3WellFormed == True:
                QMessageBox.warning(self, '请检查映射表3', flagMap3WellFormed, QMessageBox.Yes)
                return
            TransDialog = TransDlg()
            TransDialog.exec()

    def openTestDataTrans2rd(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开测试集txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            transDlg.mTestDataDir=fileDir
            self.label_tab7_testData.setText('测试集路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                data = fData.readlines()
                if data is not None:
                    self.textEdit_tab7_testData.clear()
                    if len(data) == 0:
                        QMessageBox.warning(self, '数据集为空', '请检查数据集', QMessageBox.Yes)
                    else:
                        for idx, line in enumerate(data):
                            line = line.strip()
                            self.textEdit_tab7_testData.append(line)

    def openMapping1Trans2rd(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开映射文件1，txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_tab7_mapping1.setText('映射文件1路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                self.textEdit_tab7_mapping1.clear()
                data = fData.readlines()
                if len(data)>0:
                    for idx,line in enumerate(data):
                        line=line.strip()
                        self.textEdit_tab7_mapping1.append(line)

    def openMapping2Trans2rd(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开映射文件2，txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_tab7_mapping2.setText('映射文件2路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                self.textEdit_tab7_mapping2.clear()
                data = fData.readlines()
                if len(data) > 0:
                    for idx, line in enumerate(data):
                        line = line.strip()
                        self.textEdit_tab7_mapping2.append(line)

    def openMapping3Trans2rd(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开映射文件3，txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_tab7_mapping3.setText('映射文件3路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                self.textEdit_tab7_mapping3.clear()
                data = fData.readlines()
                if len(data) > 0:
                    for idx, line in enumerate(data):
                        line = line.strip()
                        self.textEdit_tab7_mapping3.append(line)

    def closeEvent(self, event):
        skin.mRunning=False
        mvDoc = os.path.join(self.resource_path(''), 'mvTemp')
        if os.path.exists(mvDoc):
            shutil.rmtree(mvDoc)

    '''回复语模板检索'''
    def openTemplate(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开回复语模板txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_reply_openTemplate.setText('回复语模板路径：' + dataOriPath)
            self.toolButton_reply_analysisTemplate.setEnabled(True)
            self.lineEdit_reply_singleLine.setEnabled(False)
            self.toolButton_reply_singleReply.setEnabled(False)
            self.toolButton_reply_openTestNlu.setEnabled(False)
            self.toolButton_reply_saveReply.setEnabled(False)
            self.toolButton_reply_batchReply.setEnabled(False)
            self.listWidget_reply_intentTemplate.clear()
            self.listWidget_reply_slotsTemplate.clear()
            self.textBrowser_reply_replyTemplate.clear()
            self.lineEdit_reply_singleLine.clear()
            self.textBrowser_reply_singleIntent.clear()
            self.textBrowser_reply_singleSlots.clear()
            self.textBrowser_reply_singleReply.clear()
            self.listWidget_reply_testNlu.clear()
            self.listWidget_reply_saveReply.clear()
            self.textBrowser_reply_testNlu.clear()
            self.textBrowser_reply_saveReply.clear()
            self.label_reply_openTestNlu.setText('测试集（带槽位+意图）路径：')
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                data = fData.readlines()
                if data is not None:
                    self.textBrowser_reply_openTemplate.clear()
                    if len(data) == 0:
                        QMessageBox.warning(self, '模板为空', '请检查回复语模板', QMessageBox.Yes)
                    else:
                        for idx, line in enumerate(data):
                            line = line.strip()
                            self.textBrowser_reply_openTemplate.append(line)

    def analysisTemplate(self):
        flagTemplateWellFormed = checkTemplate(self.textBrowser_reply_openTemplate.toPlainText())
        if not flagTemplateWellFormed == True:
            QMessageBox.warning(self, '请检查回复语模板', flagTemplateWellFormed, QMessageBox.Yes)
            return
        self.toolButton_reply_analysisTemplate.setEnabled(False)
        intentList=list(reply.mTemplateDict.keys())
        slotsList=list(reply.mTemplateDict[list(reply.mTemplateDict.keys())[0]].keys())
        self.listWidget_reply_intentTemplate.addItems(intentList)
        self.listWidget_reply_slotsTemplate.addItems(slotsList)
        self.listWidget_reply_intentTemplate.setCurrentRow(0)
        self.listWidget_reply_slotsTemplate.setCurrentRow(0)
        self.lineEdit_reply_singleLine.setEnabled(True)
        self.toolButton_reply_singleReply.setEnabled(True)
        self.toolButton_reply_openTestNlu.setEnabled(True)
        self.toolButton_reply_saveReply.setEnabled(True)
        self.toolButton_reply_batchReply.setEnabled(True)

    def intentTemplateClicked(self,idx):
        if idx<0:
            return
        self.listWidget_reply_slotsTemplate.clear()
        self.listWidget_reply_slotsTemplate.addItems(
            list(reply.mTemplateDict[list(reply.mTemplateDict.keys())[idx]].keys()))
        self.listWidget_reply_slotsTemplate.setCurrentRow(0)

    def slotsTemplateClicked(self,idx):
        if idx<0:
            return
        self.textBrowser_reply_replyTemplate.clear()
        self.textBrowser_reply_replyTemplate.append(reply.mTemplateDict[self.listWidget_reply_intentTemplate.currentItem().text()][self.listWidget_reply_slotsTemplate.currentItem().text()])

    def singleReply(self):
        self.textBrowser_reply_singleSlots.clear()
        self.textBrowser_reply_singleIntent.clear()
        self.textBrowser_reply_singleReply.clear()
        if self.lineEdit_reply_singleLine.text() != '':
            line = self.lineEdit_reply_singleLine.text().strip()
            data=line.split('\t')
            if len(data)!=2:
                QMessageBox.warning(self, '请检查', '格式错误', QMessageBox.Yes)
                return
            labelLineComp = re.compile(r'[(](.*?)[)]', re.S)
            labelLineList = re.findall(labelLineComp, data[0])
            labelLineList.sort()
            if len(labelLineList)==0:
                self.textBrowser_reply_singleSlots.append('/')
            else:
                slotsName='_'.join(labelLineList).lower()
                self.textBrowser_reply_singleSlots.append(slotsName)
            self.textBrowser_reply_singleIntent.append(data[1])
            try:
                replyTemp=generateReplySentence(data[0],data[1])
                self.textBrowser_reply_singleReply.append(replyTemp)
            except:
                QMessageBox.warning(self, '请检查原句', line+'格式错误', QMessageBox.Yes)
                return


    def openTestNlu(self):
        dataOriPath = QFileDialog.getOpenFileName(self, '打开测试集txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
        if dataOriPath != '':
            fileDir = '/'.join(dataOriPath.split('/')[:-1])
            filePathState.mLastPath = fileDir
            self.label_reply_openTestNlu.setText('测试集（带槽位+意图）路径：' + dataOriPath)
            with open(dataOriPath, mode='r', encoding='utf-8-sig') as fData:
                data = fData.readlines()
                if data is not None:
                    self.listWidget_reply_testNlu.clear()
                    self.listWidget_reply_saveReply.clear()
                    reply.mTestData=[]
                    reply.mReply=[]
                    if len(data) == 0:
                        QMessageBox.warning(self, '测试集为空', '请检查测试集', QMessageBox.Yes)
                    else:
                        for idx, line in enumerate(data):
                            line = line.strip()
                            reply.mTestData.append(line)
                        self.listWidget_reply_testNlu.addItems(reply.mTestData)
                        self.listWidget_reply_testNlu.setCurrentRow(0)

    def testNluClicked(self,idx):
        if idx<0:
            return
        self.textBrowser_reply_testNlu.clear()
        self.textBrowser_reply_testNlu.append(self.listWidget_reply_testNlu.currentItem().text())
        if len(reply.mReply)>0:
            self.listWidget_reply_saveReply.setCurrentRow(self.listWidget_reply_testNlu.currentRow())

    def saveReplyClicked(self,idx):
        if idx<0:
            return
        self.textBrowser_reply_saveReply.clear()
        self.textBrowser_reply_saveReply.append(self.listWidget_reply_saveReply.currentItem().text())
        self.listWidget_reply_testNlu.setCurrentRow(self.listWidget_reply_saveReply.currentRow())

    def batchReply(self):
        self.listWidget_reply_saveReply.clear()
        if len(reply.mTestData)==0:
            QMessageBox.warning(self, '测试集为空', '请检查测试集', QMessageBox.Yes)
            return
        else:
            reply.mReply=[]
            for line in reply.mTestData:
                line = line.strip()
                data = line.split('\t')
                if len(data) != 2:
                    QMessageBox.warning(self, '请检查', line+'格式错误', QMessageBox.Yes)
                    return
                else:
                    try:
                        replyTemp = generateReplySentence(data[0], data[1])
                        reply.mReply.append(replyTemp)
                    except:
                        QMessageBox.warning(self, '请检查原句', line+'格式错误', QMessageBox.Yes)
                        return
            self.listWidget_reply_saveReply.addItems(reply.mReply)
            self.listWidget_reply_saveReply.setCurrentRow(self.listWidget_reply_testNlu.currentRow())

    def saveReply(self):
        if len(reply.mReply)==0:
            QMessageBox.warning(self, '请检查', '回复语为空', QMessageBox.Yes)
            return
        else:
            dataOriPath = QFileDialog.getSaveFileName(self, '保存回复语txt', filePathState.mLastPath, 'Text Files (*.txt)')[0]
            if dataOriPath != '':
                self.label_reply_saveReply.setText('回复语保存路径：'+dataOriPath)
                with open(dataOriPath, mode='w', encoding='utf-8-sig') as fData:
                    for line in reply.mReply:
                        fData.write(line + '\n')
                QMessageBox.information(self, '保存', '回复语保存成功', QMessageBox.Yes)



if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    app.setWindowIcon(QIcon(":/yx/source/yxlogo.jpg"))
    ui = YXWindow()
    ui.show()
    sys.exit(app.exec_())
