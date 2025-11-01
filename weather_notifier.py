import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class WeatherNotifier:
    def __init__(self) -> None:
        self.discord_webhook_url = os.getenv("DISCORD_WEBHOOK_URL")
        self.city = os.getenv("CITY")
        self.country_code = os.getenv("COUNTRY_CODE")
        self.debug = os.getenv("DEBUG")

    def send_discord_notification(self, message: str) -> None:
        payload = {
            "content": message
        }
        requests.post(self.discord_webhook_url, json=payload)

    def fetch_weather_data(self) -> float:
        print("City: ", self.city)
        print("Country code: ", self.country_code)
        response = requests.get("https://api.open-meteo.com/v1/forecast?latitude=59.33&longitude=18.07&current_weather=true", timeout=10)
        data = response.json()
        print("This is the data after we have converted it to json: ", data)
        if self.debug:
            print("This is the data: ", data)
        temperature = data["current_weather"]["temperature"]
        print("This is the temperature: ", temperature)
        return temperature
    
    def run(self) -> None:
        temperature = self.fetch_weather_data()
        self.send_discord_notification(f"The temperature in {self.city} is {temperature}°C")

if __name__ == "__main__":
    weather_notifier = WeatherNotifier()
    weather_notifier.run()
    
