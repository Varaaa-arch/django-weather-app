import datetime
import requests  # type: ignore[import]
from django.shortcuts import render  # type: ignore[import]  # noqa: I001
from .models import SearchHistory


def translate_weather(desc):
    if not desc:
        return "Cerah"
    
    # Kamus terjemahan manual untuk deskripsi wttr.in
    translations = {
        "patchy rain nearby": "Hujan lokal di sekitar",
        "Smoky haze": "kabut asap",
        "moderate rain": "Hujan sedang",
        "heavy rain": "Hujan lebat",
        "light rain": "Hujan ringan",
        "sunny": "Cerah",
        "clear": "Cerah",
        "partly cloudy": "Berawan sebagian",
        "cloudy": "Berawan",
        "overcast": "Mendung",
        "thunderstorm": "Badai petir",
        "light snow": "Salju ringan",
        "moderate snow": "Salju sedang",
        "heavy snow": "Salju lebat",
        "mist": "Kabut tipis",
        "fog": "Berkabut",
    }
    
    desc_lower = desc.strip().lower()
    return translations.get(desc_lower, desc.capitalize())


def index(request):
    weather_data = None
    forecast_list = []
    hourly_list = []
    city = "Jakarta"

    lat = request.GET.get("lat")
    lon = request.GET.get("lon")

    if request.method == "POST":
        user_city = request.POST.get("city", "").strip()
        if user_city:
            city = user_city
        url = f"https://wttr.in/{city}?format=j1"
    elif lat and lon:
        url = f"https://wttr.in/{lat},{lon}?format=j1"
        city = f"Lokasi GPS"
    else:
        url = f"https://wttr.in/{city}?format=j1"

    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            raw_data = response.json()
            current = raw_data.get("current_condition", [{}])[0]
            
            nearest_area = raw_data.get("nearest_area", [{}])[0]
            if nearest_area:
                area_name = nearest_area.get("areaName", [{}])[0].get("value", city)
                country = nearest_area.get("country", [{}])[0].get("value", "Indonesia")
            else:
                area_name = city
                country = "Indonesia"

            wind_speed = float(current.get("windspeedKmph", 0)) / 3.6
            raw_desc = current.get("weatherDesc", [{}])[0].get("value", "Cerah")

            weather_data = {
                "provinsi": country,
                "kotkab": area_name,
                "suhu": current.get("temp_C"),
                "kelembapan": current.get("humidity"),
                "deskripsi": translate_weather(raw_desc),
                "kecepatan_angin": round(wind_speed, 1),
                "arah_angin": current.get("winddir16Point"),
                "tutupan_awan": current.get("cloudcover"),
                "jarak_pandang": current.get("visibility"),
            }

            days_translation = {
                "Monday": "Senin", "Tuesday": "Selasa", "Wednesday": "Rabu",
                "Thursday": "Kamis", "Friday": "Jumat", "Saturday": "Sabtu", "Sunday": "Minggu"
            }

            raw_weather_days = raw_data.get("weather", [])
            for day in raw_weather_days:
                date_str = day.get("date")
                try:
                    dt = datetime.datetime.strptime(date_str, "%Y-%m-%d")
                    en_day_name = dt.strftime("%A")
                    day_name = days_translation.get(en_day_name, en_day_name)
                except ValueError:
                    day_name = date_str

                hourly_data = day.get("hourly", [{}])[0]
                raw_day_desc = hourly_data.get("weatherDesc", [{}])[0].get("value", "Cerah")

                forecast_list.append({
                    "day": day_name,
                    "max_temp": day.get("maxtempC"),
                    "min_temp": day.get("mintempC"),
                    "desc": translate_weather(raw_day_desc),
                })

            if raw_weather_days:
                raw_hours = raw_weather_days[0].get("hourly", [])
                for h in raw_hours:
                    time_raw = h.get("time", "0").zfill(4)
                    formatted_time = f"{time_raw[:2]}:{time_raw[2:]}"
                    raw_h_desc = h.get("weatherDesc", [{}])[0].get("value", "Normal")
                    
                    hourly_list.append({
                        "time": formatted_time,
                        "temp": h.get("tempC"),
                        "desc": translate_weather(raw_h_desc)
                    })

            if request.method == "POST" and user_city:
                SearchHistory.objects.update_or_create(
                    city__iexact=user_city,
                    defaults={'city': user_city.capitalize()}
                )
            
        else:
            weather_data = {"error": "Gagal mengambil data cuaca."}
            
    except requests.RequestException:
        weather_data = {"error": "Terjadi kesalahan jaringan."}

    search_history = SearchHistory.objects.order_by('-search_time')[:5]

    context = {
        "weather": weather_data,
        "forecast_list": forecast_list,
        "hourly_list": hourly_list,
        "current_city": city if request.method == "POST" else "",
        "search_history": search_history
    }

    return render(request, 'weather/weather.html', context)