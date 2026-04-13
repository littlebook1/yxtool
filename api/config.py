import base64
import hashlib
import hmac
import json

import requests
from datetime import datetime
from time import mktime
from urllib.parse import urlencode
from wsgiref.handlers import format_date_time

# Xunfei (讯飞) API credentials
API_KEY = "fd67bbfca70b36cc5bc85672886ffd77"
APP_ID = "d98849dc"
API_SECRET = "NzdlMWRhZjQ2Mzc3NDY0MDczZGZjMDk1"

# Translation endpoint URLs per language pair
TRANS_URL_DICT = {
    'cn': {
        'de': 'https://experience.api.xf-yun.com/v1/private/saf274ad2',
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
        'th': 'https://experience.api.xf-yun.com/v1/private/se0c03fce',
    },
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

# NLU (chat/dialog) endpoint
NLU_BASE_URL = 'http://athena.openspeech.cn/athena/iss'
NLU_APP_ID = '5bb06670'
