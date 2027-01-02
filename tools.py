from datetime import datetime
import requests

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_city_weather(city):
    # print(f"Fetching weather for city: {city}")
    url = f"http://wttr.in/{city}?format=3"
    try:
        response = requests.get(url,timeout=10)
        return response.text
    except requests.exceptions.RequestException as e:
        return f"Error fetching weather data: {e}"

TOOLS = [
    {
        "type": "function",
        "function":{
            "name": "get_current_time",
            "description": "Returns the current date and time in the format YYYY-MM-DD HH:MM:SS.",
            "parameters": {
                "type": "object",
                "properties":{}
            }
        }
    },
    {
        "type": "function",
        "function":{
            "name":"get_city_weather",
            "description":"Returns the current weather for a given city.",
            "parameters":{
                "type":"object",
                "properties":{
                    "city":{
                        "type":"string",
                        "description":"The name of the city to get the weather for."    
                    }
                }
            }
        }
    }
]


FUNCTION_NAMET_TO_FUNCTION = {
    "get_current_time": get_current_time ,
    "get_city_weather": get_city_weather
}