import copy
from urllib.parse import quote
from urllib.request import urlopen
import uuid
import re
from state import skillState
from time import mktime
import hashlib
import base64
import hmac
from urllib.parse import urlencode
import json
import requests
from datetime import datetime
from wsgiref.handlers import format_date_time


def trans(textOri, srclan, dstlan):
    APIKey = "fd67bbfca70b36cc5bc85672886ffd77"
    APPId = "d98849dc"
    APISecret = "NzdlMWRhZjQ2Mzc3NDY0MDczZGZjMDk1"
    urlDict = {'cn': {'de': 'https://experience.api.xf-yun.com/v1/private/saf274ad2',
                      'fr': 'https://experience.api.xf-yun.com/v1/private/saf274ad2',
                      'es': 'https://experience.api.xf-yun.com/v1/private/saf274ad2',
                      'pt': 'https://experience.api.xf-yun.com/v1/private/saf274ad2',
                      'ru': 'https://experience.api.xf-yun.com/v1/private/s4aa9d900',
                      'ar': 'https://experience.api.xf-yun.com/v1/private/sf1c922c9',
                      'ja': 'https://experience.api.xf-yun.com/v1/private/sa40d46a5',
                      'ko': 'https://experience.api.xf-yun.com/v1/private/s61edaa7a',
                      'vi': 'https://experience.api.xf-yun.com/v1/private/sc471c018',
                      'en': 'https://experience.api.xf-yun.com/v1/private/sfc834703',
                      'it': 'https://experience.api.xf-yun.com/v1/private/seb6ca32a',
                      'hi': 'https://experience.api.xf-yun.com/v1/private/sa2c18024',
                      'th': 'https://experience.api.xf-yun.com/v1/private/se0c03fce'},
               'de': {'cn': 'https://experience.api.xf-yun.com/v1/private/sec612217'},
               'fr': {'cn': 'https://experience.api.xf-yun.com/v1/private/sec612217'},
               'es': {'cn': 'https://experience.api.xf-yun.com/v1/private/sec612217'},
               'pt': {'cn': 'https://experience.api.xf-yun.com/v1/private/sec612217'},
               'ru': {'cn': 'https://experience.api.xf-yun.com/v1/private/s82ccb4b0'},
               'ar': {'cn': 'https://experience.api.xf-yun.com/v1/private/s864ed30d'},
               'ja': {'cn': 'https://experience.api.xf-yun.com/v1/private/sc90916e0'},
               'ko': {'cn': 'https://experience.api.xf-yun.com/v1/private/s3fa3b37c'},
               'vi': {'cn': 'https://experience.api.xf-yun.com/v1/private/s563bd9da'},
               'en': {'cn': 'https://experience.api.xf-yun.com/v1/private/se0ef6bfb'},
               'it': {'cn': 'https://experience.api.xf-yun.com/v1/private/s1ad43c8c'},
               'hi': {'cn': 'https://experience.api.xf-yun.com/v1/private/s080aa847'},
               'th': {'cn': 'https://experience.api.xf-yun.com/v1/private/sa49b8fe6'},
               }
    # 对应的url
    requset_url = urlDict[srclan][dstlan]
    stidx = requset_url.index("://")
    host = requset_url[stidx + 3:]
    edidx = host.index("/")
    path = host[edidx:]
    host = host[:edidx]
    now = datetime.now()
    date = format_date_time(mktime(now.timetuple()))
    signature_origin = "host: {}\ndate: {}\n{} {} HTTP/1.1".format(host, date, "POST", path)
    signature_sha = hmac.new(APISecret.encode('utf-8'), signature_origin.encode('utf-8'),
                             digestmod=hashlib.sha256).digest()
    signature_sha = base64.b64encode(signature_sha).decode(encoding='utf-8')
    authorization_origin = "api_key=\"%s\", algorithm=\"%s\", headers=\"%s\", signature=\"%s\"" % (
        APIKey, "hmac-sha256", "host date request-line", signature_sha)
    authorization = base64.b64encode(authorization_origin.encode('utf-8')).decode(encoding='utf-8')
    values = {
        "host": host,
        "date": date,
        "authorization": authorization
    }
    requset_url += "?" + urlencode(values)
    body = {
        "header": {
            "app_id": APPId,
            "uid": "3976979589",
            "did": "SR08232194000020",
            "imei": "866402031869366",
            "imsi": "460026495272910",
            "mac": "6c:92:bf:65:c6:14",
            "net_type": "wifi",
            "net_isp": "CMCC",
            "status": 3,
            "request_id": None
        },
        "parameter": {},
        "payload": {}
    }
    if srclan in ['th', 'hi', 'it'] or dstlan in ['th', 'hi', 'it']:
        body['header']['res_id'] = ''
        body['header']['data_cleaner_ttl'] = ''
        body['header']['patch_id'] = []
        body['payload']['request'] = {
            "encoding": "utf8",
            "compress": "raw",
            "format": "plain",
            "status": 3,
            "text": base64.b64encode(textOri.encode('utf-8')).decode(encoding='utf-8')
        }
        if srclan == 'th':
            body['parameter']["sa49b8fe6"] = {
                "from": srclan,
                "to": dstlan,
                "result": {
                    "encoding": "utf8",
                    "compress": "raw",
                    "format": "plain"
                }
            }
        elif srclan == 'hi':
            body['parameter']["s080aa847"] = {
                "from": srclan,
                "to": dstlan,
                "result": {
                    "encoding": "utf8",
                    "compress": "raw",
                    "format": "plain"
                }
            }
        elif srclan == 'it':
            body['parameter']["s1ad43c8c"] = {
                "from": srclan,
                "to": dstlan,
                "result": {
                    "encoding": "utf8",
                    "compress": "raw",
                    "format": "plain"
                }
            }
        elif dstlan == 'th':
            body['parameter']["cnth"] = {
                "from": srclan,
                "to": dstlan,
                "result": {
                    "encoding": "utf8",
                    "compress": "raw",
                    "format": "plain"
                }
            }
        elif dstlan == 'hi':
            body['parameter']["cnen"] = {
                "from": srclan,
                "to": dstlan,
                "result": {
                    "encoding": "utf8",
                    "compress": "raw",
                    "format": "plain"
                }
            }
        else:
            body['parameter']["cnit"] = {
                "from": srclan,
                "to": dstlan,
                "result": {
                    "encoding": "utf8",
                    "compress": "raw",
                    "format": "plain"
                }
            }
    else:
        body['parameter']["its"] = {
            "from": srclan,
            "to": dstlan,
            "result": {
                "encoding": "utf8",
                "compress": "raw",
                "format": "plain"
            }
        }
        body['payload']['input_data'] = {
            "encoding": "utf8",
            "compress": "raw",
            "format": "plain",
            "status": 3,
            "text": base64.b64encode(textOri.encode('utf-8')).decode(encoding='utf-8')
        }
    headers = {'content-type': "application/json", 'host': host, 'app_id': APPId}
    response = requests.post(requset_url, data=json.dumps(body), headers=headers)
    text = json.loads(str(response.content, encoding="utf-8"))
    # trans_result = \
    #     json.loads(str(base64.b64decode(text['payload']['result']['text']), encoding="utf-8"))['trans_result']['dst']
    try:
        trans_result = json.loads(str(base64.b64decode(text['payload']['result']['text']), encoding="utf-8"))['trans_result']['dst']
    except:
        trans_result=str(text['header'])
    return trans_result


def standard_sent(raw_sent, res_mapping):
    alter_sent = copy.deepcopy(raw_sent)
    match_str_len = 0
    for key, value in res_mapping.items():
        if raw_sent.find(key) != -1 and len(key) > match_str_len:
            alter_sent = raw_sent.replace(key, value)
            match_str_len = len(key)
    return alter_sent


def get_reply_cn(query, uid, category, scene='main'):
    url = 'http://athena.openspeech.cn/athena/iss?ver=3.1&method=query&open.dialog=true&appid=5bb06670&category={}&scene={}&text={}&uid={}&cluster_tag=DX_VIP'.format(
        category, scene, query, uid)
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
            # surplusSlots = ['name','unit']  # 协议中没有的槽
            # for surplusSlot in surplusSlots:
            #     if surplusSlot in nlucpy:
            #         nlucpy.pop(surplusSlot)
            # slots = nlucpy
            # intent = nlu['insType']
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


def slotNameMap(skill):
    if skill == 'cmd':
        slotNameMapDict = {"number": 'number', "percent": 'percent', "series": 'series', "operateObject": 'category',
                           "settingMode": 'settingMode', 'home': 'home', 'page': 'page', 'insType': 'intent'}
    elif skill == 'smartControlPro':
        slotNameMapDict = {'deviceType': 'device', 'deviceName': 'device', 'region': 'region', 'zone': 'zone',
                           'room': 'room','localDevice': 'localDevice', 'brand': 'brand', 'range': 'range',
                           'exclude': 'exclude', 'datetime': 'timeOrig', 'attrValue': 'attributeValue',
                           'attr': 'attribute', 'direction': 'direction', 'insType': 'operation'}
    elif skill == 'calc':
        slotNameMapDict = {'Calculator': 'formula', 'number': 'number'}
    elif skill == 'trans':
        slotNameMapDict = {'source': 'sourceLang', 'target': 'targetLang', 'content': 'content'}
    elif skill == 'joke':
        slotNameMapDict = {'category': 'category', 'keyword': 'category', 'name': 'category'}
    else:
        raise TypeError('抽槽技能输入错误')
    return slotNameMapDict


def intentNameMap(skill):
    if skill == 'cmd':
        intentNameMapDict = {'SINGLE_CYCLE_PLAY': 'SINGLE_CYCLE_PLAY', 'ORDER_PLAY': 'ORDER_PLAY',
                             'LOOP_PLAY': 'LOOP_PLAY', 'RANDOM_PLAY': 'RANDOM_PLAY', 'pause': 'PAUSE',
                             'RESUME_PLAY': 'RESUME_PLAY', 'REPLAY': 'REPLAY', 'CHOOSE_PREVIOUS': 'APPOINT_LAST',
                             'CHOOSE_NEXT': 'APPOINT_NEXT',
                             'CHOOSE_WHICH': 'APPOINT_WHICH', 'CHOOSE_ANOTHER': 'APPOINT_ANOTHER', 'mute': 'MUTE',
                             'unmute': 'UNMUTE', 'volume_plus': 'VOLUME_PLUS', 'volume_minus': 'VOLUME_MINUS',
                             'volume_max': 'VOLUME_MAX', 'volume_min': 'VOLUME_MIN', 'VOLUME_MID': 'VOLUME_MID',
                             'SET': 'VOLUME_SET', 'BRIGHT_UP': 'BRIGHT_UP', 'BRIGHT_DOWN': 'BRIGHT_DOWN',
                             'BRIGHT_MAX': 'BRIGHT_MAX', 'BRIGHT_MIN': 'BRIGHT_MIN', 'BRIGHT_MID': 'BRIGHT_MID',
                             'BRIGHT_SET': 'BRIGHT_SET',
                             'BACK': 'BACK', 'RESET': 'RESET', 'sleep': 'SLEEP', 'SETTING_OPEN': 'OPEN',
                             'SETTING_CLOSE': 'CLOSE'}
    elif skill == 'trans':
        intentNameMapDict = {'LAUNCH': 'LAUNCH', 'EXIT': 'EXIT', 'SWITCH': 'SWITCH', 'TRANSLATION': 'TRANSLATION'}
    else:
        raise TypeError('意图技能输入错误')
    return intentNameMapDict
