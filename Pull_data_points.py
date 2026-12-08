import requests
import os
from dotenv import load_dotenv
import json
from datetime import datetime

load_dotenv()

url = "https://gateway.isolarcloud.com.hk/openapi/getDevicePointMinuteDataList"

APPKEY        = os.getenv("SUNGROW_APP_KEY")
SECRET_KEY    = os.getenv("SUNGROW_SECRET_KEY")
CURRENT_TOKEN = "stored_token.json"


headers = {

            "x-access-key"                  : SECRET_KEY,
            "Content-Type"                  : "application/json, charset=UTF8",
            "lang"                          : "_en_US",
            "sys_code"                      : "207",
            "token"                         : CURRENT_TOKEN

}

payload = {

            "appkey"                        : APPKEY,
            "start_time_stamp"              : "20261031140000",  #strictly YYYYMMDDHHMMSS
            "end_time_stamp"                : "20261031160000",    #strictly YYYYMMDDHHMMSS
            "is_get_data_acquistion_time"   : "1",
            "minute_interval"               : "5",
            "points"                        : "p24624,p24625,p24626,p24631",
            "ps_key_list"                   : ["InsertSystemDeviceKeysHere"],
}





response = requests.post( url, json=payload, headers=headers)

Item = response.json()



Data = Item.get("result_data").get("InsertSystemDeviceKeysHere", {})


if Data is None:
    raise ValueError("The requested key was not found in results_data")


if isinstance(Data, str):
    Data = json.loads(Data)


for item in Data:
    pv_ac_w = item.get("p24624")
    es_ac_w = item.get("p24625")
    grid_ac_w = item.get("p24626")
    load_ac_w = item.get("p24631")
    Timestamp = item.get("time_stamp")


    
print ("\nHTTP Status:", response.status_code)
print(response.json())
print (Data)

with open("testdata.json", "w") as file:
    json.dump(Data, file, indent=4)