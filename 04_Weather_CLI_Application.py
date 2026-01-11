import requests  # HTTP requests bhejne ke liye library

def get_weather(city):
    try:
        # wttr.in se weather data fetch karna aur JSON me convert karna
        data = requests.get(f"http://wttr.in/{city}?format=j1").json()
        current = data["current_condition"][0]  # Current weather info

        # Weather report print karna
        print(f"\n Weather in {city.capitalize()}:")
        print(f"Temperature: {current['temp_C']}°C")
        print(f"Humidity: {current['humidity']}%")
        print(f"Wind Speed: {current['windspeedKmph']} km/h")
        print(f"Condition: {current['weatherDesc'][0]['value']}")

    except:
        # Agar kuch galat ho jaye (city invalid ya network issue)
        print("Unable to fetch weather data")

# Main program loop
print("🌤️ Weather CLI Application")
while True:
    city = input("\nEnter city name (or 'exit' to quit): ").strip()  # User se city name lena
    if city.lower() == "exit":
        print("Goodbye! 👋")  # Program exit message
        break
    elif city:  # Agar user ne kuch enter kiya ho
        get_weather(city)
    else:
        print("Please enter a valid city name.")  # Invalid input message