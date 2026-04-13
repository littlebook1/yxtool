import copy


def standard_sent(raw_sent, res_mapping):
    alter_sent = copy.deepcopy(raw_sent)
    match_str_len = 0
    for key, value in res_mapping.items():
        if raw_sent.find(key) != -1 and len(key) > match_str_len:
            alter_sent = raw_sent.replace(key, value)
            match_str_len = len(key)
    return alter_sent


def slotNameMap(skill):
    if skill == 'cmd':
        slotNameMapDict = {"number": 'number', "percent": 'percent', "series": 'series', "operateObject": 'category',
                           "settingMode": 'settingMode', 'home': 'home', 'page': 'page', 'insType': 'intent'}
    elif skill == 'smartControlPro':
        slotNameMapDict = {'deviceType': 'device', 'deviceName': 'device', 'region': 'region', 'zone': 'zone',
                           'room': 'room', 'localDevice': 'localDevice', 'brand': 'brand', 'range': 'range',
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
