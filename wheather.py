import tkinter as tk
import requests

# Replace this with your own API key from OpenWeatherMap
API_KEY = "0bbb203cde843509ca0a051e5ca80c0e"

# Get weather data
def get_weather():
    city = city_entry.get()
    if not city:
        result_label.config(text="Please enter a city name.")
        return
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if data["cod"] != 200:
            result_label.config(text="City not found.")
            return

        city_name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"].title()
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]

        output = (
            f"City: {city_name}, {country}\n"
            f"Temperature: {temp}°C\n"
            f"Condition: {weather}\n"
            f"Humidity: {humidity}%\n"
            f"Wind Speed: {wind_speed} m/s"
        )
        result_label.config(text=output)

    except Exception as e:
        result_label.config(text="Error getting weather data.")

# --- GUI ---
root = tk.Tk()
root.title("Weather Forecast")
root.geometry("400x400")
root.resizable(False, False)

tk.Label(root, text="Weather Forecast App", font=("Arial", 18)).pack(pady=15)

city_entry = tk.Entry(root, font=("Arial", 14), width=25)
city_entry.pack(pady=10)
city_entry.insert(0, "Enter city")

tk.Button(root, text="Get Weather", font=("Arial", 12), command=get_weather).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
result_label.pack(pady=20)

root.mainloop()
