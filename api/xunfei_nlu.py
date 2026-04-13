import copy
import re
import uuid
from urllib.parse import quote
from urllib.request import urlopen
import json

from state import skillState
from api.config import NLU_BASE_URL, NLU_APP_ID


def get_reply_cn(query, uid, category, scene='main'):
    url = '{base}?ver=3.1&method=query&open.dialog=true&appid={appid}&category={cat}&scene={scene}&text={text}&uid={uid}&cluster_tag=DX_VIP'.format(
        base=NLU_BASE_URL, appid=NLU_APP_ID, cat=category, scene=scene, text=query, uid=uid)
    reply = urlopen(url, timeout=100).read().decode('utf-8')
    reply = json.loads(reply)
    return reply, url


def getEntityAndIntent(skill, reply):
    if skill == 'smartControlPro':
        slots = {}
        for ele in reply['semantic'][0]['slots']:
            if re.compile(u'[\u4e00-\u9fa5]+').search(ele['value']) and ele['name'] != 'unit':
                slots[ele['name']] = ele['value']
        if '模式' in reply['text']:
            slots['attr'] = '模型'
    elif skill == 'calc':
        slots = {reply['semantic'][0]['slots'][0]['name']: reply['semantic'][0]['slots'][0]['value']}
    else:
        slots = reply['orig_semantic']['slots']
    return slots


def getCnNlu(line, idx):
    uid = skillState.mLang + str(uuid.uuid4())
    if skillState.mSkill == 'joke':
        reply, url = get_reply_cn(quote(line), uid, "IFLYTEK.jokePro", scene='main')
    elif skillState.mSkill == 'smartControlPro':
        reply, url = get_reply_cn(quote(line), uid, "IFLYTEK.smartControlPro", scene='main')
    elif skillState.mSkill == 'calc':
        reply, url = get_reply_cn(quote(line), uid, "AIUI.calc", scene='main')
    elif skillState.mSkill == 'trans':
        reply, url = get_reply_cn(quote(line), uid, "IFLYTEK.translationPro", scene='main')
    else:
        reply, url = get_reply_cn(quote(line), uid, "IFLYTEK.cmdCtrl", scene='main')
    if 'rc' in reply.keys() and reply['rc'] == 4:
        nluResult = ('数据据识', '数据据识', url)
    else:
        nlu = getEntityAndIntent(skillState.mSkill, reply)
        nlucpy = copy.deepcopy(nlu)
        if skillState.mSkill == 'cmd':
            if 'insType' in nlucpy:
                if 'operation' in nlucpy:
                    nlucpy.pop('operation')
                nlucpy.pop('insType')
                slots = nlucpy
                intent = nlu['insType']
            else:
                if 'operation' in nlucpy:
                    nlucpy.pop('operation')
                    slots = nlucpy
                    intent = nlu['operation']
                else:
                    slots = nlucpy
                    intent = '无'
        elif skillState.mSkill in ['trans', 'joke']:
            nlucpy.pop('operation')
            slots = nlucpy
            intent = nlu['operation']
        elif skillState.mSkill == 'smartControlPro':
            slots = nlucpy
            intent = 'CONTROL'
        else:
            slots = nlucpy
            intent = 'CALCULATE'
        nluResult = (slots, intent, url)
    return nluResult


def getCnReply(line, idx):
    uid = skillState.mLang + str(uuid.uuid4())
    reply, url = get_reply_cn(quote(line), uid, "", scene='main_box')
    if 'rc' in reply.keys() and reply['rc'] == 4:
        answer = '数据据识'
    else:
        answer = reply['voice_answer'][0]['content']
    return answer, url
