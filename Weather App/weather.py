import os
from dotenv import load_dotenv
import requests
import pprint

load_dotenv()

def get_weather():
    
    print(   "**** Welcome to Weather App ****")
    request_url = f"http://api.weatherapi.com/v1/current.json?appid={os.getenv(API_KEY)}&q=London&aqi=yes"
    
    