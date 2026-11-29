#  this will fetch current weather (temp and wind speed  ) for sny latitude and longitude using a free OPen-Meteo API
#vamos!!
import sys
import requests
if len(sys.argv)!=3:
    sys.exit("Usage: python weatherApi.py LAT LON") # LAT means latitude and LON for longitude
try:
    lat=float(sys.argv[1])
    lon=float(sys.argv[2])
except ValueError:
    sys.exit("LAT and LON must be numbers")
response=requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude": lat, "longitude": lon, "current_weather": True},timeout=10)
response.raise_for_status()
now=response.json()["current_weather"]
print(f"Current temperature: {now['temperature']}°C")        
print(f"Current wind speed: {now['windspeed']} km/h")        