import requests
r=requests.get("https://api.weatherapi.com/v1/current.json?key=b502376a6cd343679a140430260402&q=mumbai&aqi=no")
print (r.json())