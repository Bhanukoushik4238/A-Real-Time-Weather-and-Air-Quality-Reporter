# Note : All in done is in an close enviroment using virtual environment
# requesrt is a libeary that is used for interacting with internet and from api we get accurate data
# Imported all the libeary 
import requests
import sys
# These is API:KEY that is required for fetching the aqi for specific city
My_AQI_API_KEY = "c0dfc0c959ea862f388d38c221a4f8a4292c7311" 
def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python project.py <city, state, country>")
    location = ",".join(sys.argv[1:])
    if My_AQI_API_KEY == "My_API_KEY":
        sys.exit("Error: Please replace 'My_API_KEY' with your actual AQI API key in project.py")
    try:
        weather_data = get_weather_data(location)
        # Location is passed using latitude and longitude
        lat = weather_data['nearest_area'][0]['latitude']
        lon = weather_data['nearest_area'][0]['longitude']
        aqi_data = get_aqi_data(lat, lon, My_AQI_API_KEY)
        parsed_weather = parse_weather_data(weather_data)
        parsed_aqi = parse_aqi_data(aqi_data)
        output = format_output(parsed_weather, parsed_aqi)
        print(output)
        
    except requests.RequestException as e:
        sys.exit(f"Error fetching data: {e}")
    except (KeyError, IndexError):
        sys.exit(f"Could not find weather or AQI data for '{location}'.Please enter correct deatils")
    except Exception as e:
        sys.exit(f"An unexpected error occurred: {e}")


def get_weather_data(location):
    url = f"https://wttr.in/{location}?format=j1" # These is an 'wttr.in' api that provides or help to retrive the data of wether for specifici city 
    response = requests.get(url) # GET METHOD IS USED FETCH THE DATA
    response.raise_for_status() 
    return response.json() # Making sure data is returned in json format



def get_aqi_data(lat, lon, api_key):
    url = f"https://api.waqi.info/feed/geo:{lat};{lon}/?token={api_key}" # These is where API KEY is required for fetching the aqi of specific location, i have passed lat and lan as a parameter
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


def parse_weather_data(data):
    current_condition = data['current_condition'][0]
    nearest_area = data['nearest_area'][0]
    # Using parse im only fetching the data i need for showing in the output not the whole data that came from api for that parse is used
    parsed = {
        'city': nearest_area['areaName'][0]['value'],
        'country': nearest_area['country'][0]['value'],
        'temp_C': current_condition['temp_C'],
        'condition': current_condition['weatherDesc'][0]['value'],
        'humidity': current_condition['humidity'],
        'latitude': nearest_area['latitude'],
        'longitude': nearest_area['longitude']
    }
    return parsed


def parse_aqi_data(data):
    if data.get("status") != "ok":
        return {"aqi": "N/A"}
    aqi_value = data.get("data", {}).get("aqi")
    return {"aqi": aqi_value if aqi_value is not None else "N/A"}


def format_output(weather_data, aqi_data):
    # Formatting the Output
    city = weather_data['city']
    country = weather_data['country']
    temp = weather_data['temp_C']
    condition = weather_data['condition']
    humidity = weather_data['humidity']
    lat = weather_data['latitude']
    lon = weather_data['longitude']
    aqi = aqi_data['aqi']
    
    return (
        f"Report for {city}, {country}:\n"
        f"  - Coordinates: Lat {lat}, Lon {lon}\n"
        f"  - Temperature: {temp}°C\n"
        f"  - Condition: {condition}\n"
        f"  - Humidity: {humidity}%\n"
        f"  - Air Quality Index (AQI): {aqi}"
    )

if __name__ == "__main__":
    main()
