"""import json
import requests
import sys

if len(sys.argv)!=2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=10&term=weezer"+ sys.argv[1])    
# this prints everything about the track
#print(json.dumps(response.json() ,indent=2))



# to make it print only what i need a going to do this
obj= response.json()
# now for each results in that response i will only print the track Name
for result in obj["results"]:
    print(result["trackName"])"""
import requests
from dotenv import load_dotenv
import os
from pprint import pprint
load_dotenv()
def get_current_weather():
    print("-----get current weather conditions------")
    city=input("\nenter any city name:")


    requests_url=f'https://api.openweathermap.org/data/4.0/onecall/current?appid={os.getenv("API key")}&q={city}&units=imperial'
    #print(requests_url)
    weather_data=requests.get(requests_url).json()
    pprint(weather_data)
if __name__=="__main__" :   
    get_current_weather()    