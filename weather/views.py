import requests  # type: ignore[import]  # noqa: I001
from django.shortcuts import render  # type: ignore[import]  # noqa: I001, RUF100
from .models import SearchHistory


def index(request):
    weather_data = None
    city = "Jakarta"

    if request.method == "POST":
        user_city = request.POST.get("city", "").strip()
        if user_city:
            city = user_city

    # Menggunakan wttr.in format JSON
    url = f"https://wttr.in/{city}?format=j1&lang=id"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            raw_data = response.json()
            current = raw_data.get("current_condition", [{}])[0]
            
            # Bulatkan kecepatan angin jadi 1 angka di belakang koma
            wind_speed = float(current.get("windspeedKmph", 0)) / 3.6

            weather_data = {
                "provinsi": "Indonesia",
                "kotkab": city.capitalize(),
                "kecamatan": "",
                "suhu": current.get("temp_C"),
                "kelembapan": current.get("humidity"),
                "deskripsi": current.get("lang_id", [{}])[0].get("value") or current.get("weatherDesc", [{}])[0].get("value"),
                "kecepatan_angin": round(wind_speed, 1),
                "arah_angin": current.get("winddir16Point"),
                "tutupan_awan": current.get("cloudcover"),
                "jarak_pandang": current.get("visibility"),
            }
            
            # SIMPAN KE DATABASE: Pastikan nilai city valid dan tidak kosong
            if city:
                SearchHistory.objects.update_or_create(
                    city__iexact=city,
                    defaults={'city': city.capitalize()}
                )
            
        else:
            weather_data = {"error": "Kota tidak ditemukan. Coba nama kota lain."}
            
    except requests.RequestException:
        weather_data = {"error": "Terjadi kesalahan jaringan."}

    # Ambil 5 riwayat pencarian terakhir
    search_history = SearchHistory.objects.order_by('-search_time')[:5]

    context = {
        "weather": weather_data,
        "current_city": city,
        "search_history": search_history
    }

    return render(request, 'weather/weather.html', context)