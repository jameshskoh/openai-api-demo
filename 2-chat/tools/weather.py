import string
from urllib.parse import urlencode

import requests


def get_weather(city: string):
    print(f"Actual city is {city}")
    city_query = urlencode({"contains": city + "@location__location_name"})

    base_url = f"https://api.data.gov.my/weather/forecast?{city_query}"

    try:
        response = requests.get(base_url)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None
