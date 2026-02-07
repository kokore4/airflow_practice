import requests
from datetime import datetime
import yaml


class OpenWeather:

    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5"

    def get_current_weather(self, city, units="metric", lang="ru"):
        """Получить текущую погоду"""
        url = f"{self.base_url}/weather"
        params = {
            "q": city,
            "appid": self.api_key,
            "units": units,  # metric, imperial, standard
            "lang": lang
        }

        response = requests.get(url, params=params)
        data = response.json()

        if data.get("cod") != 200:
            return {"error": data.get("message", "Unknown error")}

        return {
            "Город": data["name"],
            "Страна": data["sys"]["country"],
            "Температура": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "Влажность": data["main"]["humidity"],
            "Давление": data["main"]["pressure"],
            "Погода": data["weather"][0]["description"],
            "Скорость ветра": data["wind"]["speed"],
            "Рассвет": datetime.fromtimestamp(data["sys"]["sunrise"]).strftime('%H:%M'),
            "Закат": datetime.fromtimestamp(data["sys"]["sunset"]).strftime('%H:%M'),
        }

    # def write_to_yaml(self, infile):
    #     current_time = datetime.now().strftime("%Y.%m.%d %H-%M-%S")
    #     f_name = '/programs/PythonWeather/' + str(current_time) + '.yaml'
    #     with open(f_name, 'w', encoding='utf-8') as file:
    #         yaml.dump(infile, file, default_flow_style=False, allow_unicode=True, sort_keys=False)
    #     print(f_name)

    def load_and_read_yaml(self, outfile):
        with open(outfile, 'r', encoding='utf-8') as file:
            data = yaml.safe_load(file)
            print(data)
            return data



# obj.write_to_yaml(obj.get_current_weather('Moscow'))
# obj.load_and_read_yaml('2026-01-18 22.17.02.yaml')
