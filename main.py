from flask import Flask, render_template
import requests

API_key='b502376a6cd343679a140430260402'
url='http://api.weatherapi.com/v1/current.json?key={}&q={}&aqi={}'

app=Flask(__name__)

def api_call(place):
    r=requests.get(url.format(API_key,place,"no")).json()
    return r

@app.route('/')
def index():
    place="London"
    response=api_call(place)
    print (response)


    weather={
        "temp":response["current"]["temp_c"],
        "condition":response["current"]["condition"]["text"],
        "icon":response["current"]["condition"]["icon"],
        "humidity":response["current"]["humidity"],
        "feels_like":response["current"]["feelslike_c"],
        "city":response["location"]["name"],
        "country":response["location"]["country"]
    }
    return render_template("index.html",weather=weather)

if __name__=="__main__":
    app.run(debug=True)
