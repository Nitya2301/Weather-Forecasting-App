from datetime import datetime
import requests
from config import API_KEY, BASE_URL, FORECAST_URL 


def get_weather(city):
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        # Convert Unix timestamps to readable time
        sunrise = datetime.fromtimestamp(
            data["sys"]["sunrise"]
        ).strftime("%I:%M %p")

        sunset = datetime.fromtimestamp(
            data["sys"]["sunset"]
        ).strftime("%I:%M %p")

        weather_data = {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": data["main"]["temp"],
            "temp_min": data["main"]["temp_min"],
            "temp_max": data["main"]["temp_max"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "wind_speed": data["wind"]["speed"],
            "weather": data["weather"][0]["main"],
            "description": data["weather"][0]["description"],
            "visibility": data["visibility"],
            "icon": data["weather"][0]["icon"],

            # New fields
            "sunrise": sunrise,
            "sunset": sunset,
            "lat": data["coord"]["lat"],
            "lon": data["coord"]["lon"],
        }

        return weather_data

    return None

def get_forecast(city):

    url = f"{FORECAST_URL}?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        print("Total entries:", len(data["list"]))

        forecast = []
        seen_dates = set()

        for item in data["list"]:

            date = item["dt_txt"].split()[0]

            if date not in seen_dates:

                seen_dates.add(date)

                forecast.append({
                    "date": datetime.strptime(
                        date,
                        "%Y-%m-%d"
                    ).strftime("%a, %d %b"),

                    "temp": item["main"]["temp"],
                    "humidity": item["main"]["humidity"],
                    "description": item["weather"][0]["description"],
                    "icon": item["weather"][0]["icon"]
                })

            if len(forecast) == 5:
                break

        return forecast

    return None

def get_air_quality(lat, lon):

    url = f"https://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        aqi = data["list"][0]["main"]["aqi"]

        pollutants = data["list"][0]["components"]

        air_quality = {
            "aqi": aqi,
            "pm2_5": pollutants["pm2_5"],
            "pm10": pollutants["pm10"],
            "co": pollutants["co"],
            "no2": pollutants["no2"],
            "o3": pollutants["o3"]
        }

        return air_quality

    return None

def get_hourly_forecast(city):

    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        hourly = []

        for item in data["list"][:8]:

            hourly.append({
                "time": datetime.strptime(
                    item["dt_txt"],
                    "%Y-%m-%d %H:%M:%S"
                ).strftime("%I %p"),

                "temp": item["main"]["temp"],

                "icon": item["weather"][0]["icon"],

                "description": item["weather"][0]["description"]
            })

        return hourly

    return None