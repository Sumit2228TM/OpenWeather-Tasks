

import requests

API_KEY = ""
city = "Pune"

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"


response = requests.get(url)

if response.status_code == 200:
    data= response.json()
    
    temp = data["main"]["temp"]
    condition = data["weather"][0]["main"]
    humidity = data["main"]["humidity"]
    
    temp_in_c = temp - 273.15
    
    print(f" City: {city}")
    print(f" Temperature : {temp_in_c:.2f}C")
    print(f" Description : {condition}")
    print(f" Humidity % : {humidity}")

else:
    print("Error",response.status_code)