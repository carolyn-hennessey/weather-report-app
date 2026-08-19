import requests
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
URL = "https://api.openweathermap.org/data/2.5/weather"
OPENAI_CLIENT = OpenAI(
        api_key=os.getenv("DUKE_AI_GATEWAY_API_KEY"),
        base_url="https://litellm.oit.duke.edu/v1",
    )



def write_weather_limerick(city, temp, humidity, description):
    payload = {
        "model" : "gpt-5.4-mini",
        "input" : f"Write a limerick aboout the weather in {city} described by a weather app as: {description}. The temperature is {temp} degrees celsius and the humidy is {humidity} percent."
    }

    response = OPENAI_CLIENT.responses.create(
        model="gpt-5.2",
        instructions="You are a helpful assistant here spice up the weather forecast for a user.",
        input=f"Write a limerick aboout the weather in {city} described by a weather app as: {description}. The temperature is {temp} degrees celsius and the humidy is {humidity} percent.",
    )

    reply = response.output[0].content[0].text
    print("About the weather: \n", reply)

def get_weather(city):
    """
    Fetch weather for the given city and print it nicely.
    """
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    
    response = requests.get(URL, params=params)
    
    data = response.json()
    
    city_name = data["name"]
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]
    
    write_weather_limerick(city_name, temp, humidity, description )

if __name__ == "__main__":
    city = input("What city do you need the weather for? ")

    get_weather(city)