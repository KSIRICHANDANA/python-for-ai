import math

from math import sqrt, pi

sqrt(16)

import random

number = random.randint(1,20)
choice = random.choice(["apple", "banana", "orange"])

import datetime
today = datetime.date.today()
now = datetime.datetime.now()

import os
current_dir = os.getcwd()

import json
data = {"name": "Alice", "age": 28}
json_string = json.dumps(data)


import pandas as pd
import numpy as np
import matplotlib as mp



import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(data)

type(data)

data["current"]["temperature_2m"]

def get_weather(latitude, longitude):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m")
    data = response.json()
    return data['current']['temperature_2m']

paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)

print(f"Paris temp: {paris_temp}")
print(f"London temp: {london_temp}")
print(f"Tokyo temp: {tokyo_temp}")


