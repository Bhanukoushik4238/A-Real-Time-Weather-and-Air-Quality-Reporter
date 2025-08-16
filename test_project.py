import pytest
import requests
from project import parse_weather_data, parse_aqi_data, format_output, get_weather_data
def test_parse_weather_data():
    sample_data = {
        'current_condition': [{'temp_C': '10', 'weatherDesc': [{'value': 'Sunny'}], 'humidity': '50'}],
        'nearest_area': [{'areaName': [{'value': 'Test City'}], 'country': [{'value': 'Testland'}],'latitude': '10.000', 'longitude': '20.000'}]
    }
    expected = {'city': 'Test City', 'country': 'Testland', 'temp_C': '10', 'condition': 'Sunny', 'humidity': '50','latitude': '10.000','longitude': '20.000'}
    assert parse_weather_data(sample_data) == expected

def test_parse_aqi_data():
    sample_valid = {"status": "ok", "data": {"aqi": 55}}
    assert parse_aqi_data(sample_valid) == {"aqi": 55}
    sample_no_aqi = {"status": "ok", "data": {}}
    assert parse_aqi_data(sample_no_aqi) == {"aqi": "N/A"}
    sample_error = {"status": "error", "data": "Invalid location"}
    assert parse_aqi_data(sample_error) == {"aqi": "N/A"}
def test_format_output():
    weather_data = {'city': 'Metropolis', 'country': 'USA', 'temp_C': '22', 'condition': 'Partly cloudy', 'humidity': '65','latitude': '40.7128','longitude': '-74.0060'}
    aqi_data = {'aqi': 78}
    expected_string = (
        "Report for Metropolis, USA:\n"
        "  - Coordinates: Lat 40.7128, Lon -74.0060\n"
        "  - Temperature: 22°C\n"
        "  - Condition: Partly cloudy\n"
        "  - Humidity: 65%\n"
        "  - Air Quality Index (AQI): 78"
    )
    assert format_output(weather_data, aqi_data) == expected_string