from state import reply,skillState
import re


def checkTemplate(text):
    reply.mTemplateDict = {}
    if text.strip() == '':
        return '测试集数据为空'
    lines = text.split('\n')
    for line in lines:
        tmpData = line.strip('\n').split('\t')
        if len(tmpData) != 3:
            return line + ' 格式错误'
        slotsTemplate = tmpData[0]
        intentTemplate = tmpData[1]
        replyTemplate = tmpData[2]
        if intentTemplate not in skillState.mSkillDict[skillState.mSkill]['intent']:
            return line + ' 模板意图不在协议列表中'
        dollarComp = re.compile(r'[$]', re.S)
        dollarList = re.findall(dollarComp, replyTemplate)
        if len(dollarList)%2==1:
            return line + ' 回复语$数量为奇数'
        if slotsTemplate == '/':
            labelTempComp = re.compile(r'[$](.*?)[$]', re.S)
            labelTempList = re.findall(labelTempComp, replyTemplate)
            if len(labelTempList) != 0:
                return line + ' 槽位标签与回复语模板不对应'
        else:
            slotsList = slotsTemplate.lower().split('_')
            slotsList.sort()
            slotsDict={}
            slotsSet=set([x.lower() for x in slotsList])
            slotsAgreementSet=set([x.lower() for x in skillState.mSkillDict[skillState.mSkill]['ner']])
            if not slotsSet.issubset(slotsAgreementSet):
                return line+' 模板槽位不在协议列表中'
            for slot in slotsList:
                if slot.lower() not in slotsDict:
                    slotsDict[slot.lower()]=1
                else:
                    slotsDict[slot.lower()]+=1
            slotsTemplate = '_'.join(slotsList).lower()
            labelTempComp = re.compile(r'[$](.*?)[$]', re.S)
            labelTempList = re.findall(labelTempComp, replyTemplate)
            labelTempList.sort()
            labelTempDict={}
            for labelTemp in labelTempList:
                if labelTemp.lower() not in labelTempDict:
                    labelTempDict[labelTemp.lower()]=1
                else:
                    labelTempDict[labelTemp.lower()]+=1
            # 筛选
            for keyTemp in labelTempDict:
                if keyTemp not in slotsDict:
                    return line + ' 槽位标签与回复语模板不对应'
                else:
                    if labelTempDict[keyTemp]>slotsDict[keyTemp]:
                        return line + ' 槽位标签与回复语模板不对应'
                    else:
                        pass
            # labelTemplate = '_'.join(labelTempList).lower()
            # if slotsTemplate != labelTemplate:
            #     return line + '槽位标签与回复语模板不对应'
        if intentTemplate not in reply.mTemplateDict.keys():
            reply.mTemplateDict[intentTemplate] = {}
        if slotsTemplate not in reply.mTemplateDict[intentTemplate]:
            reply.mTemplateDict[intentTemplate][slotsTemplate] = replyTemplate
        else:
            return line + ' 存在重复项'
    return True

def generateReplySentence(lineEntity, intent):
    entityLineComp = re.compile(r'[[](.*?)[]]', re.S)
    labelLineComp = re.compile(r'[(](.*?)[)]', re.S)
    entityLineList = re.findall(entityLineComp, lineEntity)
    labelLineList = re.findall(labelLineComp, lineEntity)
    nlu = {'entity': {}, 'intent': intent}
    for i in range(len(labelLineList)):
        label = labelLineList[i].lower()
        if label not in nlu['entity']:
            nlu['entity'][label] = [entityLineList[i]]
        else:
            nlu['entity'][label].append(entityLineList[i])
    labelLineList.sort()
    if intent in reply.mTemplateDict:
        if len(labelLineList) == 0:
            slotsTemplate = '/'
        else:
            slotsTemplate = '_'.join(labelLineList).lower()
        if slotsTemplate in reply.mTemplateDict[intent]:
            reply_template = reply.mTemplateDict[intent][slotsTemplate]
        else:
            return '模板不覆盖此语料' + lineEntity
    else:
        return '模板不覆盖此语料' + lineEntity
    labelTempComp = re.compile(r'[$](.*?)[$]', re.S)
    labelTempList = re.findall(labelTempComp, reply_template)
    for i in range(len(labelTempList)):
        labelTempLower = labelTempList[i].lower()
        reply_template = reply_template.replace('$' + labelTempList[i] + '$', nlu['entity'][labelTempLower][0], 1)
        nlu['entity'][labelTempLower] = nlu['entity'][labelTempLower][1:]
    reply_template = reply_template[0].upper() + reply_template[1:]
    return reply_template
