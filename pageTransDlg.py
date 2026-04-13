import re
from state import transDlg

def checkChat(text):
    transDlg.mChatData = []
    if text.strip() == '':
        return '测试集数据为空'
    lines = text.split('\n')
    for line in lines:
        data = line.strip().split('\t')
        if len(data)>1:
            return '测试集：' + line + '，格式有误'
        transDlg.mChatData.append(data[0])
    return True



def checkTest(text):
    transDlg.mTestData = []
    if text.strip() == '':
        return '测试集数据为空'
    lines = text.split('\n')
    entComp = re.compile(r'[[](.*?)[]]', re.S)
    labelComp = re.compile(r'[(](.*?)[)]', re.S)
    for line in lines:
        data = line.strip().split('\t')
        if len(data) == 2:
            nerLine = ' '.join(data[0].split())
            entList = re.findall(entComp, nerLine)
            labelList = re.findall(labelComp, nerLine)
            if len(labelList) != len(entList):
                return '测试集：' + line + '，格式有误'
            transDlg.mTestData.append(data)
        else:
            return '测试集：' + line + '，格式有误'
    return True


def checkMap1(text):
    transDlg.mResMappingFirst = {}
    mapping1Data = text.split('\n')
    for line in mapping1Data:
        line = line.strip()
        if line == '':
            continue
        data = line.split('\t')
        if len(data) == 2:
            key, value = line.split('\t')
        elif len(data) == 3:
            key, value, flag = line.split('\t')
        else:
            return '映射文件1：' + line + '，格式有误'
        if key not in transDlg.mResMappingFirst:
            transDlg.mResMappingFirst[key] = value
        else:
            return '映射文件1：' + line + '，存在重复项'
    return True


def checkMap2(text):
    transDlg.mResMappingSecond = {}
    mapping2Data = text.split('\n')
    for line in mapping2Data:
        line = line.strip()
        if line == '':
            continue
        data = line.split('\t')
        if len(data) == 2:
            key, value = line.split('\t')
        elif len(data) == 3:
            key, value, flag = line.split('\t')
        else:
            return '映射文件2：' + line + '，格式有误'
        if key not in transDlg.mResMappingSecond:
            transDlg.mResMappingSecond[key] = value
        else:
            return '映射文件2：' + line + '，存在重复项'
    return True


def checkMap3(text):
    transDlg.mResMappingThird = {}
    mapping3Data = text.split('\n')
    for line in mapping3Data:
        line = line.strip()
        if line == '':
            continue
        data = line.split('\t')
        if len(data) == 2:
            transword, oriwordLine = line.strip().split('\t')
        elif len(data) == 3:
            transword, oriwordLine, flag = line.strip().split('\t')
        else:
            return '映射文件3：' + line + '，格式有误'
        oriwordList = oriwordLine.split('@')
        for oriword in oriwordList:
            if oriword.lower() not in transDlg.mResMappingThird:
                transDlg.mResMappingThird[oriword.lower()] = transword.lower()
            else:
                return '映射文件3：' + line + '，存在重复项'
    return True
