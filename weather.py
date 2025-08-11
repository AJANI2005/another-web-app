from dotenv import load_dotenv
from pprint import pprint

import requests
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")


def get_weather(city="London"):
    # error handling
    if not bool(city.strip()):
        city = "London"

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    response = requests.get(url)
    return response.json()


if __name__ == "__main__":
    print("\n** Get Weather **\n")
    city = input("City: ")

    # error handling
    if not bool(city.strip()):
        city = "London"

    pprint("\n")
    pprint(get_weather(city))
