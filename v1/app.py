#Import Libraries 

import requests
from dotenv import load_dotenv
import os 
import json

load_dotenv()

BASE_URL = "https://api.football-data.org/v4"
API_KEY = os.getenv('API_KEY')

#Connect to the API
r = requests.get(BASE_URL+"/competitions/BSA/standings", headers={"X-Auth-Token":API_KEY})

if r.status_code == 200:
    print("API Connected!")
    json_object = json.loads(r.content)
    json_readable = json.dumps(json_object, indent=2)
    print(f"This is the content: {json_readable}")
else: 
    print("API Not Connected. Try again.")


