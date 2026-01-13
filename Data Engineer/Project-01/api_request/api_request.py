import requests

api_key = "a88671d22000cfec73b61b7a03d607de"
url = f"http://api.weatherstack.com/current?access_key={api_key}&query=Vietnam"


def fetch_data():
    print("fetching data from API...")
    try:
        response = requests.get(url)
        response.raise_for_status()
        print("API request successful!")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        raise


# fetch_data(url)

# def mock_fetch_data():
#     print("mock fetching data from API...")
#     mock_response = {"request":{"type":"City","query":"New York, United States of America","language":"en","unit":"m"},"location":{"name":"New York","country":"United States of America","region":"New York","lat":"40.714","lon":"-74.006","timezone_id":"America\/New_York","localtime":"2026-01-11 19:59","localtime_epoch":1768161540,"utc_offset":"-5.0"},"current":{"observation_time":"12:59 AM","temperature":2,"weather_code":176,"weather_icons":["https:\/\/cdn.worldweatheronline.com\/images\/wsymbols01_png_64\/wsymbol_0025_light_rain_showers_night.png"],"weather_descriptions":["Patchy rain nearby"],"astro":{"sunrise":"07:20 AM","sunset":"04:49 PM","moonrise":"01:00 AM","moonset":"11:29 AM","moon_phase":"Waning Crescent","moon_illumination":47},"air_quality":{"co":"216.85","no2":"14.15","o3":"55","so2":"3.95","pm2_5":"2.85","pm10":"2.95","us-epa-index":"1","gb-defra-index":"1"},"wind_speed":31,"wind_degree":289,"wind_dir":"WNW","pressure":1012,"precip":0,"humidity":67,"cloudcover":25,"feelslike":-4,"uv_index":0,"visibility":16,"is_day":"no"}}
#     print("Mock API request successful!")
#     return mock_response
