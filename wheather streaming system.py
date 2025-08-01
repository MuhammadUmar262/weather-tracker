import requests
import pandas as pd
import matplotlib.pyplot as plt
import time

#  Step 1: Function to get latitude and longitude of city
def get_coordinates(city_name):
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1"
    response = requests.get(geo_url)
    data = response.json()

    if "results" in data and len(data["results"]) > 0:
        city_info = data["results"][0]
        return city_info["latitude"], city_info["longitude"], city_info["name"], city_info["country"]
    else:
        return None, None, None, None

#  Step 2: Function to get current weather
def get_current_temperature(lat, lon):
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m"
    response = requests.get(weather_url)
    data = response.json()

    if "current" in data:
        return data["current"]["temperature_2m"]
    else:
        return None

#  Step 3: Main Function
def main():
    city = input(" Enter your city name: ").capitalize()
    lat, lon, real_city, country = get_coordinates(city)

    if lat is None:
        print(" City not found. Please try again.")
        return

    print(f"\n Location found: {real_city}, {country}")
    print(" Fetching real-time temperature...\n")

    temps = []
    timestamps = []

    for i in range(5):  # Fetch 5 times after every 5 seconds (simulate live)
        temp = get_current_temperature(lat, lon)
        if temp is not None:
            print(f" Temperature in {real_city}: {temp}°C")
            temps.append(temp)
            timestamps.append(pd.Timestamp.now().strftime("%H:%M:%S"))
        else:
            print(" Unable to get temperature.")
        time.sleep(5)

    #  Create DataFrame
    df = pd.DataFrame({'Time': timestamps, 'Temperature': temps})
    print("\n Temperature Record:")
    print(df)

    #  Optional Plot
    plt.plot(df['Time'], df['Temperature'], marker='o', color='skyblue')
    plt.title(f"Real-time Temperature in {real_city}")
    plt.xlabel("Time")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

#  Run the program
if __name__ == "__main__":
    main()
