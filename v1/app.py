#Import Libraries 

import requests
from dotenv import load_dotenv
import os 
import pandas as pd
import json

load_dotenv()

BASE_URL = "https://api.football-data.org/v4"
API_KEY = os.getenv('API_KEY')

def fetchLeagueData():
    #Connect to the API
    r = requests.get(BASE_URL+"/competitions/BSA/standings", headers={"X-Auth-Token":API_KEY})

    if r.status_code == 200:
        print("API Connected!")
        league_object = json.loads(r.content)
        league_readable = json.dumps(league_object, indent=2)
        print(f"This is the content: {league_readable}")
        return league_object
    else: 
        print("API Not Connected. Try again.")
    

if __name__ == "__main__":
    standings = fetchLeagueData()

