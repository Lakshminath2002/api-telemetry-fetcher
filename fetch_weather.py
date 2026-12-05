import json
import urllib.request
import urllib.error
from typing import Optional, Dict

def fetch_city_weather(latitude: float, longitude: float) -> Optional[Dict]:
    """
    Fetches real-time temperature and wind speed data from the Open-Meteo public API
    using only Python's standard library (zero external dependencies).
    """
    url = (
        f"https://open-meteo.com?"
        f"latitude={latitude}&longitude={longitude}&current_weather=true"
    )
    
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Python-Telemetry-Client/1.0"})
        with urllib.request.urlopen(req, timeout=10) as response:
            if response.status != 200:
                print(f"Error: Received unexpected status code {response.status}")
                return None
            
            raw_data = response.read().decode("utf-8")
            parsed_json = json.loads(raw_data)
            return parsed_json.get("current_weather", {})

    except urllib.error.URLError as e:
        print(f"Network error occurred while reaching API: {e.reason}")
        return None
    except json.JSONDecodeError:
        print("Error: Failed to parse JSON response from server.")
        return None

if __name__ == "__main__":
    # Coordinates for Hyderabad, India
    HYD_LAT, HYD_LON = 17.3850, 78.4867
    
    print("Fetching live environmental telemetry...")
    weather_data = fetch_city_weather(HYD_LAT, HYD_LON)
    
    if weather_data:
        print("--- Live Telemetry Report ---")
        print(f"Temperature: {weather_data.get('temperature')} °C")
        print(f"Wind Speed:  {weather_data.get('windspeed')} km/h")
        print(f"Timestamp:   {weather_data.get('time')} UTC")
    else:
        print("Telemetry fetch failed.")
