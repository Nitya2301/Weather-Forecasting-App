import requests

def get_current_city():
    try:
        response = requests.get("https://ipinfo.io/json", timeout=5)

        data = response.json()

        print(data)

        return data.get("city")

    except Exception as e:
        print(e)
        return None