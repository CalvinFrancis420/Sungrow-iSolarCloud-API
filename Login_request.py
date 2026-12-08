import requests
import os
from dotenv import load_dotenv
import json

load_dotenv()

# Use this script to retrive a new token from Sungrow API. 

url = "https://gateway.isolarcloud.com.hk"  # This is for HK/international region please change based on region and documentation.

        
USERNAME    = os.getenv("SUNGROW_USERNAME")
PASSWORD    = os.getenv("SUNGROW_PASSWORD")
APPKEY     = os.getenv("SUNGROW_APP_KEY")
SECRECT_KEY = os.getenv("SUNGROW_SECRET_KEY")
CURRENT_TOKEN = "stored_token.json"



headers =  {"x-access-key" :  SECRECT_KEY,
            "Content-Type" : "application/json, charset=UTF-8",
            "sys_code"     : "207"
            }
payload = {

        "appkey":       APPKEY,
        "user_account":  USERNAME,
        "user_password": PASSWORD
 
}

response = requests.post(f"{url}/openapi/login", json=payload, headers=headers, timeout=30)

print(response.status_code)
print(response.json())

Data = response.json()

TOKEN = Data.get("result_data").get("token")

print (TOKEN)


with open(CURRENT_TOKEN, "w") as file:
        json.dump(TOKEN, file)
