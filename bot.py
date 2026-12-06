
import telebot
import requests

TOKEN = "9028447508:AAEuUeui8aLKVUSLwYeRsVNWSvPa2oj3GeU"
bot = telebot.TeleBot(TOKEN)

def get_weather(city):
    try:
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count": 1, "language": "ru"},
            timeout=10
        ).json()

        if "results" not in geo:
            return f"Город {city} не найден. Проверь название и попробуй еще раз."

        place = geo["results"][0]

        w = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": "temperature_2m,wind_speed_10m"
            },
            timeout=10
        ).json()

        temp = w["current"]["temperature_2m"]
        wind = w["current"]["wind_speed_10m"]

        return f"{place['name']}: {temp}°C, ветер {wind} км/ч\nДанные: Open-Meteo.com"

    except requests.RequestException:
        return "Не получилось связаться с сервисом погоды. Попробуй позже."


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Напиши название города, и я скажу погоду.")


@bot.message_handler(func=lambda message: True)
def weather(message):
    bot.reply_to(message, get_weather(message.text))


bot.infinity_polling()
 
