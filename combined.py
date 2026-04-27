import requests
from datetime import datetime

API_KEY = ""
city = input("Provide city name - ")
print(" ")

choice = int(input("Type 1 for Daily Weather Update OR Type 2 for 3 Days Weather Forecast - "))
print(" ")
cnt=40 

url1 = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
url2 = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&cnt={cnt}&appid={API_KEY}&units=metric"

if choice == 1:
    url = url1
else:
    url = url2
    
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    if choice == 1:
        lat = data["coord"]["lat"]
        lon = data["coord"]["lon"]
        
    else:
        lat = data["city"]["coord"]["lat"]
        lon = data["city"]["coord"]["lon"]
    
    url_aqi = f"http://api.openweathermap.org/data/2.5/air_pollution/forecast?lat={lat}&lon={lon}&appid={API_KEY}"
    
    if choice == 1:
        temp = data["main"]["temp"]
        condition = data["weather"][0]["main"]
        humidity = data["main"]["humidity"]
        
        aqi_res = requests.get(url_aqi).json()
        aqi = aqi_res["list"][0]["components"]["pm2_5"]
        
        print(f" City: {city}")
        print(f" Temperature : {temp:.2f}C")
        print(f" Description : {condition}")
        print(f" Humidity % : {humidity}")
        print(f" AQI : {aqi}")
    
    else :
        aqi_data = requests.get(url_aqi).json()
        
        temp_sums = {}
        hum_sums = {}
        aqi_sums = {}
        counts = {}
        aqi_counts = {}

        for item in data["list"]:
            day = item["dt_txt"].split(" ")[0]  
            
            if day not in temp_sums:
                temp_sums[day] = 0
                hum_sums[day] = 0
                counts[day] = 0
            
            temp_sums[day] += item["main"]["temp"]
            hum_sums[day] += item["main"]["humidity"]
            counts[day] += 1
            
            for a_item in aqi_data["list"]:
                a_day = datetime.fromtimestamp(a_item["dt"]).strftime('%Y-%m-%d')
                if a_day not in aqi_sums:
                    aqi_sums[a_day] = aqi_counts[a_day] = 0
                aqi_sums[a_day] += a_item["components"]["pm2_5"]
                aqi_counts[a_day] += 1
            

        print(f"3-Day Average Forecast Starting Tomorrow ({city})")
        
        cutoff_date = "2026-04-17"
        output_limit = 0
        for day in sorted(temp_sums.keys()):
            
            if day <= cutoff_date:
                continue
            
            if output_limit < 3:
                avg_temp = temp_sums[day] / counts[day] 
                avg_hum = hum_sums[day] / counts[day]
                if day in aqi_sums and aqi_counts[day] > 0:
                    avg_aqi = aqi_sums[day] / aqi_counts[day]
                else:
                    avg_aqi = 0
                print(f"Date: {day} | Avg Temp: {avg_temp:.2f}C | Avg Humidity: {avg_hum:.2f}% | Avg AQI : {avg_aqi:.2f}")
                output_limit += 1
            
else:
    print("Error",response.status_code)


    
#ashish@krishagni.com/sri@krishagni.com AQI Humidity Temp 

    