import requests  # type: ignore[import]
from django.shortcuts import render  # type: ignore[import]  # noqa: I001


def index(request):
    weather_data = None
    
    city = "Jakarta"

    if request.method == "POST":
        user_city = request.POST.get("city", "").strip()
        if user_city:
            city = user_city

    # Ganti string di bawah ini dengan API Key OpenWeather lu yang asli
    api_key = "9bc4e5d0ae7907eff9aed7255c73eaf3"
    
    # URL OpenWeather (satuan metric untuk Celsius)
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city},ID&units=metric&appid={api_key}&lang=id"

    try:
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            raw_data = response.json()
            
            weather_data = {
                "provinsi": "Indonesia",
                "kotkab": raw_data.get("name"),
                "kecamatan": raw_data.get("sys", {}).get("country"),
                "suhu": raw_data.get("main", {}).get("temp"),
                "kelembapan": raw_data.get("main", {}).get("humidity"),
                "deskripsi": raw_data.get("weather", [{}])[0].get("description", "").capitalize(),
                "kecepatan_angin": raw_data.get("wind", {}).get("speed"),
                "arah_angin": raw_data.get("wind", {}).get("deg"),
                "tutupan_awan": raw_data.get("clouds", {}).get("all"),
                "jarak_pandang": raw_data.get("visibility", 0) / 1000,  # Konversi meter ke kilometer
            }
        else:
            weather_data = {"error": "Kota tidak ditemukan atau API Key belum valid."}
            
    except requests.RequestException:
        weather_data = {"error": "Terjadi kesalahan jaringan."}

    context = {
        "weather": weather_data,
        "current_city": city
    }

    return render(request, 'weather/weather.html', context)