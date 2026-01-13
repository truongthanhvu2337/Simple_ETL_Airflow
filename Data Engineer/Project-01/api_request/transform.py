CITY_ACRONYMS = {
    "New York": "NY",
    "Ho Chi Minh City": "HCM",
    "Hanoi": "HN",
}


def transform_weather_data(raw_data):
    city_full = raw_data["location"]["name"]

    city_acronym = CITY_ACRONYMS.get(city_full, city_full)

    return {
        "city": city_acronym,
        "temperature": raw_data["current"]["temperature"],
        "weather_description": raw_data["current"]["weather_descriptions"][0],
        "wind_speed": raw_data["current"]["wind_speed"],
        "time": raw_data["location"]["localtime"],
        "utc_offset": raw_data["location"]["utc_offset"]
    }
