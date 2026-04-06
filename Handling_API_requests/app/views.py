import requests
from django.shortcuts import render

API_KEY='your_openweathermap_api_key'

def index(request):
    weather=error=None
    if request.method=='POST':
        city=request.POST.get('city','')
        try:
            r=requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric').json()
            if r.get('cod')==200:
                weather={'city':r['name'],'temp':r['main']['temp'],'desc':r['weather'][0]['description'],
                         'humidity':r['main']['humidity'],'wind':r['wind']['speed']}
            else:
                error=r.get('message','City not found')
        except Exception as e:
            error=str(e)
    return render(request,'index.html',{'weather':weather,'error':error})
