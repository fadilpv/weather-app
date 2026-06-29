from django.shortcuts import render
import requests

API_KEY = "412e703f86d74d889a292635262906"

def home(request):

    weather = {}

    if request.method == "POST":

        city = request.POST.get("city")

        url = f"https://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

        response = requests.get(url)

        data = response.json()

        if "error" not in data:

            weather = {
                "city": data["location"]["name"],
                "country": data["location"]["country"],
                "temperature": data["current"]["temp_c"],
                "humidity": data["current"]["humidity"],
                "condition": data["current"]["condition"]["text"],
                "icon": data["current"]["condition"]["icon"],
            }

        else:
            weather = {
                "error":"City not found"
            }

    return render(request,"home.html",{"weather":weather})
