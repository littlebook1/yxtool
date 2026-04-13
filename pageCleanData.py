from state import cleanTagState, skillState, reply
import re


def nerSelect():
    cleanTagState.mDataForm = 'ner'


def intentSelect():
    cleanTagState.mDataForm = 'intent'


def replySelect():
    cleanTagState.mDataForm = 'reply'


def checkLine(line, idx):
    entityComp = re.compile(r'[[](.*?)[]]', re.S)
    labelComp = re.compile(r'[(](.*?)[)]', re.S)
    bracketsLeftComp = re.compile(r'[[]', re.S)
    bracketsRightComp = re.compile(r'[]]', re.S)
    parenthesesLeftComp = re.compile(r'[(]', re.S)
    parenthesesRightComp = re.compile(r'[)]', re.S)
    if line.strip() == '':
        cleanTagState.mErrorData.append(['空行', idx])
        return False
    if cleanTagState.mDataForm == 'intent':
        nerIntent = line.split('\t')
        if len(nerIntent) != 2:
            cleanTagState.mErrorData.append([line, idx])
            return False
        else:
            ner = nerIntent[0]
            intent = nerIntent[1]
            if intent not in skillState.mSkillDict[skillState.mSkill]['intent']:
                cleanTagState.mErrorData.append([line, idx])
                return False
    else:
        ner = line
    if ner.strip() == '':
        cleanTagState.mErrorData.append(['空行', idx])
        return False
    entityList = re.findall(entityComp, ner)
    labelList = re.findall(labelComp, ner)
    if len(re.findall(bracketsLeftComp, ner)) != len(re.findall(bracketsRightComp, ner)):
        cleanTagState.mErrorData.append([line, idx])
        return False
    if len(re.findall(parenthesesLeftComp, ner)) != len(re.findall(parenthesesRightComp, ner)):
        cleanTagState.mErrorData.append([line, idx])
        return False
    if len(entityList) != len(labelList):
        cleanTagState.mErrorData.append([line, idx])
        return False
    for i in range(len(entityList)):
        if '[' in entityList[i] or ']' in entityList[i] or '(' in entityList[i] or ')' in entityList[i] or '[' in \
                labelList[i] or ']' in labelList[i] or '(' in labelList[i] or ')' in labelList[i]:
            cleanTagState.mErrorData.append([line, idx])
            return False
    else:
        for label in labelList:
            if label not in skillState.mSkillDict[skillState.mSkill]['ner'] or label == '':
                cleanTagState.mErrorData.append([line, idx])
                return False
    for i in range(len(labelList)):
        cleanTagState.mSkillDict[skillState.mSkill][labelList[i]].add(entityList[i])
    return True


def checkTemplateTxt(lines):
    reply.mTemplateDict = {}
    for idx, line in enumerate(lines):
        tmpData = line.strip('\n').split('\t')
        if len(tmpData) != 3:
            cleanTagState.mErrorData.append([line + ' 格式错误', idx])
        slotsTemplate = tmpData[0]
        intentTemplate = tmpData[1]
        replyTemplate = tmpData[2]
        if intentTemplate not in skillState.mSkillDict[skillState.mSkill]['intent']:
            cleanTagState.mErrorData.append([line + ' 模板意图不在协议列表中', idx])
            continue
        dollarComp = re.compile(r'[$]', re.S)
        dollarList = re.findall(dollarComp, replyTemplate)
        if len(dollarList) % 2 == 1:
            cleanTagState.mErrorData.append([line + ' 回复语$数量为奇数', idx])
            continue
        if slotsTemplate == '/':
            labelTempComp = re.compile(r'[$](.*?)[$]', re.S)
            labelTempList = re.findall(labelTempComp, replyTemplate)
            if len(labelTempList) != 0:
                cleanTagState.mErrorData.append([line + ' 槽位标签与回复语模板不对应', idx])
        else:
            slotsList = slotsTemplate.lower().split('_')
            slotsList.sort()
            slotsDict = {}
            slotsSet = set([x.lower() for x in slotsList])
            slotsAgreementSet = set([x.lower() for x in skillState.mSkillDict[skillState.mSkill]['ner']])
            if not slotsSet.issubset(slotsAgreementSet):
                cleanTagState.mErrorData.append([line + ' 模板槽位不在协议列表中', idx])
                continue
            for slot in slotsList:
                if slot.lower() not in slotsDict:
                    slotsDict[slot.lower()] = 1
                else:
                    slotsDict[slot.lower()] += 1
            slotsTemplate = '_'.join(slotsList).lower()
            labelTempComp = re.compile(r'[$](.*?)[$]', re.S)
            labelTempList = re.findall(labelTempComp, replyTemplate)
            labelTempList.sort()
            labelTempDict = {}
            for labelTemp in labelTempList:
                if labelTemp.lower() not in labelTempDict:
                    labelTempDict[labelTemp.lower()] = 1
                else:
                    labelTempDict[labelTemp.lower()] += 1
            # 筛选
            for keyTemp in labelTempDict:
                if keyTemp not in slotsDict:
                    cleanTagState.mErrorData.append([line + ' 槽位标签与回复语模板不对应', idx])
                    break
                else:
                    if labelTempDict[keyTemp] > slotsDict[keyTemp]:
                        cleanTagState.mErrorData.append([line + ' 槽位标签与回复语模板不对应', idx])
                        break
                    else:
                        pass
            else:
                continue
        if intentTemplate not in reply.mTemplateDict.keys():
            reply.mTemplateDict[intentTemplate] = {}
        if slotsTemplate not in reply.mTemplateDict[intentTemplate]:
            reply.mTemplateDict[intentTemplate][slotsTemplate] = replyTemplate
        else:
            cleanTagState.mErrorData.append([line + ' 存在重复项', idx])
            continue
