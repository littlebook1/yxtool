from state import addSen,skillState
import xlrd
import json
import re
import regex

def openResult(resultPath):
    resultXLSData = xlrd.open_workbook(resultPath).sheet_by_index(0)
    nrows = resultXLSData.nrows  # 行
    resultDataList = []
    for irow in range(1, nrows):
        if resultXLSData.cell(irow, 1).value == 'False':
            resultDict = json.loads(resultXLSData.cell(irow, 2).value)
            resultData = {'words': resultDict['string'], 'marks': [], 'idx': irow - 1}
            for iString in range(len(resultDict['string'])):
                for ent in resultDict['entities']:
                    if ent['start'] <= iString < ent['end']:
                        if iString == ent['start']:
                            resultData['marks'].append('B-' + ent['type'])
                        else:
                            resultData['marks'].append('I-' + ent['type'])
                        break
                else:
                    resultData['marks'].append('O')
            resultDataList.append(resultData)
    addSen.mResult = resultDataList

def openTest(testOriPath):
    entityComp = re.compile(r'[[](.*?)[]]', re.S)
    labelComp = re.compile(r'[(](.*?)[)]', re.S)
    with open(testOriPath, mode='r', encoding='utf-8-sig') as fTest:
        testLines = fTest.readlines()
    testDataList = []
    for testLine in testLines:
        testLine = testLine.strip()
        entityList = entityComp.findall(testLine)
        labelList = labelComp.findall(testLine)
        for idxEntities in range(len(entityList)):
            testLine = testLine.replace('[' + entityList[idxEntities] + ']', '*').replace('(' + labelList[idxEntities] + ')', '')
        testLine = testLine.replace(u'\xa0', ' ')
        if skillState.mLang not in ['cn','ja','ko','th']:
            testWords = testLine.split(' ')
        else:
            testWords = regex.findall(r'\X', testLine)
        testData = {'words': [], 'marks': []}
        iEntity = 0
        for word in testWords:
            if word != '' and word != ' ':
                if word != '*':
                    testData['words'].append(word)
                    testData['marks'].append('O')
                else:
                    if skillState.mLang not in ['cn','ja','ko','th']:
                        entityWords = entityList[iEntity].split(' ')
                    else:
                        entityWords = regex.findall(r'\X', entityList[iEntity])
                    iLabel = 0
                    for entity in entityWords:
                        if entity != '' and entity != ' ':
                            if iLabel == 0:
                                testData['words'].append(entity)
                                testData['marks'].append('B-' + labelList[iEntity])
                            else:
                                testData['words'].append(entity)
                                testData['marks'].append('I-' + labelList[iEntity])
                            iLabel += 1
                    iEntity += 1
        testDataList.append(testData)
    addSen.mTest = testDataList

def createLostSen():
    sent_add = set()
    for result in addSen.mResult:
        idx = result['idx']
        if result['words'] != addSen.mTest[idx]['words']:
            wordSet = []
            label = 'O'
            for i in range(len(result['marks'])):
                if result['marks'][i] == 'O':
                    label = 'O'
                    wordSet.append(result['words'][i])
                else:
                    if label != result['marks'][i][2:]:
                        label = result['marks'][i][2:]
                        wordSet.append('[' + label + ']')
                    else:
                        continue
            if skillState.mLang not in ['cn','ja','ko','th']:
                sentLine = ' '.join(wordSet)
            else:
                sentLine = ''.join(wordSet)
            sent_add.add(sentLine)
            continue
        result_dict = {'words': result['words'], 'marks': addSen.mTest[idx]['marks'], 'results': result['marks']}
        # 句式起始位置
        idxStart = 0
        idxEntityStart = 0
        lastMark = 'O'
        for idxWord in range(len(result_dict['words'])):
            if result_dict['marks'][idxWord] == result_dict['results'][idxWord]:
                idxStart += 1
                if result_dict['marks'][idxWord] == 'O':
                    if lastMark == 'O':
                        idxEntityStart += 1
                    else:
                        idxEntityStart = idxStart
                else:
                    if lastMark == 'O':
                        idxEntityStart = idxStart
            else:
                idxStart = min(idxStart, idxEntityStart)
                break
            lastMark = result_dict['marks'][idxWord]

        # 句式结束位置
        idxEnd = len(result_dict['marks']) - 1
        idxEntityEnd = len(result_dict['marks']) - 1
        lastMark = 'O'
        for idxWord in range(len(result_dict['words']) - 1, 0, -1):
            if result_dict['marks'][idxWord] == result_dict['results'][idxWord]:
                idxEnd -= 1
                if result_dict['marks'][idxWord] == 'O':
                    if lastMark == 'O':
                        idxEntityEnd -= 1
                    else:
                        idxEntityEnd = idxEnd
                else:
                    if lastMark == 'O':
                        idxEntityEnd = idxEnd
            else:
                idxEnd = max(idxEnd, idxEntityEnd)
                break
            lastMark = result_dict['marks'][idxWord]
        if idxStart > idxEnd:
            continue
        if result_dict['marks'][idxStart] != 'O':
            if idxStart >= 3:
                idxStart = idxStart - 3
            else:
                idxStart = 0
        if result_dict['marks'][idxEnd] != 'O':
            if idxEnd <= len(result_dict['marks']) - 1 - 3:
                idxEnd = idxEnd + 3
            else:
                idxEnd = len(result_dict['marks']) - 1
        if result_dict['marks'][idxStart:idxEnd + 1] == ['O'] * (idxEnd - idxStart + 1):
            # 全部为O
            i = 0
            while i < 3 and idxStart - i > 0:
                if result_dict['marks'][idxStart - i - 1] == 'O':
                    i += 1
                else:
                    i -= 1
                    break
            j = 0
            while j < 3 and idxEnd + j < len(result_dict['marks']) - 1:
                if result_dict['marks'][idxEnd + j + 1] == 'O':
                    j += 1
                else:
                    j -= 1
                    break
            idxStart -= i
            idxEnd += j

        # 补充句式
        sent_data = []
        tag = 'O'
        for i in range(max(0, idxStart), min(idxEnd + 1, len(result_dict['words']))):
            if result_dict['marks'][i] == 'O':
                sent_data.append(result_dict['words'][i])
                tag = 'O'
            else:
                if result_dict['marks'][i][2:] != tag:
                    sent_data.append('[' + result_dict['marks'][i][2:] + ']')
                    tag = result_dict['marks'][i][2:]
        if skillState.mLang not in ['cn','ja','ko','th']:
            sentLine = ' '.join(sent_data)
        else:
            sentLine = ''.join(sent_data)
        sent_add.add(sentLine)
    sentAddList=[]
    for line in sent_add:
        line=line.replace('##','')
        sentAddList.append(line)
    addSen.mSentAdd = sentAddList

def addLostSen():
    labelList = skillState.mSkillDict[skillState.mSkill]['ner']
    labelDict = {}
    content = '\n'.join(addSen.mTrain)
    for label in labelList:
        entityComp = re.compile(r'[[](.*?)[)]', re.S)
        entity = entityComp.findall(content)
        for ent in entity:
            if label in ent:
                labelDict['[' + label + ']'] = '[' + ent.split(']')[0] + '](' + label + ')'
                break
    for i in range(len(addSen.mSentAdd) - 1):
        line1 = addSen.mSentAdd[i]
        line2 = addSen.mSentAdd[i + 1]
        for label in labelDict:
            line1 = line1.replace(label, labelDict[label])
            line2 = line2.replace(label, labelDict[label])
        if skillState.mLang not in ['cn','ja','ko','th']:
            addSen.mTrainAddSen.append(line1 + ' ' + line2)
        else:
            addSen.mTrainAddSen.append(line1 + line2)
