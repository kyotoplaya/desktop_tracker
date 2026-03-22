import requests
import json
from math import floor

class Weather:
    api = "99c9669400fe6df53e36c6028db7e451"
    city = "oryol"


    def __init__(self):
        self.get_json()

    # def get_json(self):
    #     with open('test.json', 'r', encoding='utf-8') as f:
    #         self.weather_json = json.loads(f.read())

    def get_json(self):
        with requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={self.city}&appid={self.api}') as r:
            self.weather_json = json.loads(r.text)


    def get_icon(self, main):
        with open('icons.json', 'r', encoding="utf-8") as f:
            return json.loads(f.read())[main] 
        
    def print_temp(self):
        temp = self.weather_json["main"]["temp"] - 273.15
        print(f"Температура ~ {floor(temp)}°C")

    def print_wind(self):
        wind_speed = self.weather_json["wind"]["speed"]
        wind_deg = int(self.weather_json["wind"]["deg"])
        wind_gust = self.weather_json["wind"]["gust"]
        arrow = None

        if 0 < wind_deg < 45: arrow = "↑"
        if 45 < wind_deg < 90: arrow = "↗"
        if 90 < wind_deg < 135: arrow = "→"
        if 135 < wind_deg < 180: arrow = "↘"
        if 180 < wind_deg < 225: arrow = "↓"
        if 225 < wind_deg < 270: arrow = "↙"
        if 270 < wind_deg < 315: arrow = "←"
        if 315 < wind_deg < 360: arrow = "↖"

        print(f"Ветер {wind_speed} м/с, порывы до {wind_gust} м/с {arrow}")
    
    def print_pressure_humidity(self):
        pressure = floor(self.weather_json["main"]["pressure"]  * 0.7506)
        humidity = self.weather_json["main"]["humidity"]
        print(f"Давление {pressure} мм.рт.с, влажность {humidity}%")

    def print_weather(self):

        main = self.weather_json["weather"][0]["main"]
        icon = self.get_icon(main)

        print(icon[0])
        print(icon[1], end="")

        self.print_temp()

        print(icon[2], end="")

        self.print_wind()

        print(icon[3], end="")

        self.print_pressure_humidity()

        for i in range(4, 7): print(icon[i])

