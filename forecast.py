import requests

API_KEY = ""
city = "Pune"

#https://pro.openweathermap.org/data/2.5/forecast/hourly?q={city}&appid={API_KEY}

url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}"

response = requests.get(url)

if response.status_code == 200:
    data= response.json()

    for item in data["list"]:
        time = item["dt_txt"]
        temp = item["main"]["temp"]
        condition = item["weather"][0]["main"]
        humidity = item["main"]["humidity"]
    
        temp_in_c = temp-273
    
        print(f"Time: {time}")
        print(f"Temperature:{temp_in_c:.2f}C")
        print(f"Description - {condition}")
        print(f"Humidity %: {humidity}")
        print(" ")

else:
    print("Error",response.status_code)