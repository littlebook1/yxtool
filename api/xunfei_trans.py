import base64
import hashlib
import hmac
import json
from datetime import datetime
from time import mktime
from urllib.parse import urlencode
from wsgiref.handlers import format_date_time

import requests

from api.config import API_KEY, APP_ID, API_SECRET, TRANS_URL_DICT


def trans(textOri, srclan, dstlan):
    requset_url = TRANS_URL_DICT[srclan][dstlan]
    stidx = requset_url.index("://")
    host = requset_url[stidx + 3:]
    edidx = host.index("/")
    path = host[edidx:]
    host = host[:edidx]
    now = datetime.now()
    date = format_date_time(mktime(now.timetuple()))
    signature_origin = "host: {}\ndate: {}\n{} {} HTTP/1.1".format(host, date, "POST", path)
    signature_sha = hmac.new(API_SECRET.encode('utf-8'), signature_origin.encode('utf-8'),
                             digestmod=hashlib.sha256).digest()
    signature_sha = base64.b64encode(signature_sha).decode(encoding='utf-8')
    authorization_origin = "api_key=\"%s\", algorithm=\"%s\", headers=\"%s\", signature=\"%s\"" % (
        API_KEY, "hmac-sha256", "host date request-line", signature_sha)
    authorization = base64.b64encode(authorization_origin.encode('utf-8')).decode(encoding='utf-8')
    values = {
        "host": host,
        "date": date,
        "authorization": authorization
    }
    requset_url += "?" + urlencode(values)
    body = {
        "header": {
            "app_id": APP_ID,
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
                "from": srclan, "to": dstlan,
                "result": {"encoding": "utf8", "compress": "raw", "format": "plain"}
            }
        elif srclan == 'hi':
            body['parameter']["s080aa847"] = {
                "from": srclan, "to": dstlan,
                "result": {"encoding": "utf8", "compress": "raw", "format": "plain"}
            }
        elif srclan == 'it':
            body['parameter']["s1ad43c8c"] = {
                "from": srclan, "to": dstlan,
                "result": {"encoding": "utf8", "compress": "raw", "format": "plain"}
            }
        elif dstlan == 'th':
            body['parameter']["cnth"] = {
                "from": srclan, "to": dstlan,
                "result": {"encoding": "utf8", "compress": "raw", "format": "plain"}
            }
        elif dstlan == 'hi':
            body['parameter']["cnen"] = {
                "from": srclan, "to": dstlan,
                "result": {"encoding": "utf8", "compress": "raw", "format": "plain"}
            }
        else:
            body['parameter']["cnit"] = {
                "from": srclan, "to": dstlan,
                "result": {"encoding": "utf8", "compress": "raw", "format": "plain"}
            }
    else:
        body['parameter']["its"] = {
            "from": srclan, "to": dstlan,
            "result": {"encoding": "utf8", "compress": "raw", "format": "plain"}
        }
        body['payload']['input_data'] = {
            "encoding": "utf8",
            "compress": "raw",
            "format": "plain",
            "status": 3,
            "text": base64.b64encode(textOri.encode('utf-8')).decode(encoding='utf-8')
        }
    headers = {'content-type': "application/json", 'host': host, 'app_id': APP_ID}
    response = requests.post(requset_url, data=json.dumps(body), headers=headers)
    text = json.loads(str(response.content, encoding="utf-8"))
    try:
        trans_result = json.loads(str(base64.b64decode(text['payload']['result']['text']), encoding="utf-8"))['trans_result']['dst']
    except:
        trans_result = str(text['header'])
    return trans_result
