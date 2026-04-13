class skillState(object):
    mLang = 'en'  # 'cn','en','ja','ru','fr','es','ar','ko','de','th','vi','it','pt','hi'
    mLangDict = {'cn': '中', 'en': '英', 'ja': '日', 'ru': '俄', 'fr': '法', 'es': '西', 'ar': '阿', 'ko': '韩', 'de': '德',
                 'th': '泰', 'vi': '越', 'it': '意', 'pt': '葡', 'hi': '印'}
    mRoute = 'customized'
    mRouteDict = {'customized': ['app', 'phone', 'tvChannel', 'weather', 'music', 'radio', 'mapU', 'video', 'schedule'],
                  'translation': ['joke', 'trans', 'cmd', 'calc', 'smartControlPro', 'chat']}
    mSkillTransDict = {'app': '应用', 'phone': '电话', 'tvChannel': '电视频道', 'weather': '天气', 'music': '音乐', 'radio': '收音机',
                       'mapU': '地图导航', 'video': '影视点播', 'schedule': '闹钟', 'joke': '笑话', 'trans': '翻译', 'cmd': '命令控制',
                       'calc': '计算器', 'smartControlPro': '智能家居', 'chat': '闲聊'}
    mSkill = 'app'
    mSkillDict = {
        'app': {'ner': ['category', 'name', 'price'], 'intent': ['LAUNCH', 'EXIT', 'DOWNLOAD', 'UNINSTALL', 'QUERY']},
        'phone': {'ner': ['name', 'number'], 'intent': ['CALL_NUMBER', 'VIDEO_CALL', 'COMMAND_REDIAL_CALLS']},
        'tvChannel': {'ner': ['category', 'lang', 'location', 'name', 'payment', 'resolution'],
                      'intent': ['SEARCH_CHANNEL']},
        'weather': {'ner': ['air', 'cloth', 'datetime', 'feel', 'humidity', 'life', 'location', 'precipitation', 'sun',
                            'temperature', 'uv', 'weather', 'wind'],
                    'intent': ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']},
        'music': {'ner': ['artist', 'gender', 'lang', 'song', 'source'],
                  'intent': ['REQUEST_MUSIC', 'CHANGE_MUSIC', 'COMMAND_QUERY_SINGER_NAME', 'COMMAND_BLACKLIST',
                             'COMMAND_INSERT']},
        'radio': {'ner': ['category', 'code', 'location', 'name', 'waveband'], 'intent': ['SEARCH_RADIO']},
        'mapU': {'ner': ['avoidLoc', 'distance', 'endLoc', 'landmark', 'startLoc'],
                 'intent': ['ASK_DIRECTION', 'QUERY_DISTANCE', 'QUERY_TIME', 'AVOID_AWAY']},
        'video': {'ner': ['artist', 'category', 'datetime', 'lang', 'name', 'tag', 'company', 'timeDescr', 'episode'],
                  'intent': ['REQUEST_VIDEO', 'RANDOM_VIDEO', 'CHANGE_VIDEO']},
        'schedule': {'ner': ['datetime', 'content', 'scope'],
                     'intent': ['CREATE_SCHEDULE', 'VIEW_SCHEDULE', 'CANCEL_SCHEDULE', 'CREATE_CLOCK', 'VIEW_CLOCK',
                                'CANCEL_CLOCK']},
        'joke': {'ner': ['category'], 'intent': ['QUERY']},
        'trans': {'ner': ['sourceLang', 'targetLang', 'content'],
                  'intent': ['LAUNCH', 'EXIT', 'SWITCH', 'TRANSLATION']},
        'cmd': {'ner': ['number', 'percent', 'series', 'category', 'settingMode', 'home', 'page'],
                'intent': ['SINGLE_CYCLE_PLAY', 'ORDER_PLAY', 'LOOP_PLAY', 'RANDOM_PLAY', 'PAUSE', 'RESUME_PLAY',
                           'REPLAY', 'APPOINT_LAST', 'APPOINT_NEXT', 'APPOINT_WHICH', 'APPOINT_ANOTHER', 'MUTE',
                           'UNMUTE', 'VOLUME_PLUS', 'VOLUME_MINUS', 'VOLUME_MAX', 'VOLUME_MIN', 'VOLUME_MID',
                           'VOLUME_SET', 'BRIGHT_UP', 'BRIGHT_DOWN', 'BRIGHT_MAX', 'BRIGHT_MIN', 'BRIGHT_MID',
                           'BRIGHT_SET', 'BACK', 'RESET', 'SLEEP', 'OPEN', 'CLOSE']},
        'calc': {'ner': ['formula'], 'intent': ['CALCULATE']},
        'smartControlPro': {
            'ner': ['device', 'region', 'zone', 'room', 'localDevice', 'brand', 'range', 'exclude', 'timeOrig',
                    'attributeValue', 'attribute', 'direction', 'operation'], 'intent': ['CONTROL']},
        'chat': {'ner': [], 'intent': []}
    }
