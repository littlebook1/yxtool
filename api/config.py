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
# 请替换为你自己的讯飞开放平台凭证：https://console.xfyun.cn/
API_KEY = "YOUR_API_KEY"
APP_ID = "YOUR_APP_ID"
API_SECRET = "YOUR_API_SECRET"

# 翻译接口 URL，格式：https://itrans.xf-yun.com/v1/its
# 请根据讯飞开放平台分配的服务地址填写
TRANS_URL_DICT = {
    'cn': {
        'de': 'YOUR_CN_DE_URL',
        'fr': 'YOUR_CN_FR_URL',
        'es': 'YOUR_CN_ES_URL',
        'pt': 'YOUR_CN_PT_URL',
        'ru': 'YOUR_CN_RU_URL',
        'ar': 'YOUR_CN_AR_URL',
        'ja': 'YOUR_CN_JA_URL',
        'ko': 'YOUR_CN_KO_URL',
        'vi': 'YOUR_CN_VI_URL',
        'en': 'YOUR_CN_EN_URL',
        'it': 'YOUR_CN_IT_URL',
        'hi': 'YOUR_CN_HI_URL',
        'th': 'YOUR_CN_TH_URL',
    },
    'de': {'cn': 'YOUR_DE_CN_URL'},
    'fr': {'cn': 'YOUR_FR_CN_URL'},
    'es': {'cn': 'YOUR_ES_CN_URL'},
    'pt': {'cn': 'YOUR_PT_CN_URL'},
    'ru': {'cn': 'YOUR_RU_CN_URL'},
    'ar': {'cn': 'YOUR_AR_CN_URL'},
    'ja': {'cn': 'YOUR_JA_CN_URL'},
    'ko': {'cn': 'YOUR_KO_CN_URL'},
    'vi': {'cn': 'YOUR_VI_CN_URL'},
    'en': {'cn': 'YOUR_EN_CN_URL'},
    'it': {'cn': 'YOUR_IT_CN_URL'},
    'hi': {'cn': 'YOUR_HI_CN_URL'},
    'th': {'cn': 'YOUR_TH_CN_URL'},
}

# NLU (chat/dialog) endpoint
NLU_BASE_URL = 'YOUR_NLU_BASE_URL'
NLU_APP_ID = 'YOUR_NLU_APP_ID'
