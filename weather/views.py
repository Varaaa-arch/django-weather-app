import requests  # type: ignore[import]
from django.shortcuts import render  # type: ignore[import]  # noqa: I001


def index(request):
    weather_data = None
    
    # Default pakai adm4 Jakarta Pusat kalau belum search, atau bisa diubah sesuai keinginan
    adm4_code = "31.71.03.1001" 

    # Kalau user melakukan POST (klik tombol Cari)
    if request.method == "POST":
        city_query = request.POST.get("city")
        # (Opsional/Pengembangan nanti): Kalau lu mau bikin pencarian berdasarkan nama wilayah, 
        # nanti bisa dicocokkan dengan API pencarian wilayah BMKG. 
        # Untuk sementara kita biarkan atau handle error-nya dulu.
    
    url = f"https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4={adm4_code}"

    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            raw_data = response.json()
            
            lokasi = raw_data.get("lokasi", {})
            data_list = raw_data.get("data", [])
            
            if data_list:
                cuaca_group = data_list[0].get("cuaca", [])
                if cuaca_group and cuaca_group[0]:
                    cuaca_sekarang = cuaca_group[0][0]
                    
                    weather_data = {
                        "provinsi": lokasi.get("provinsi"),
                        "kotkab": lokasi.get("kotkab"),
                        "kecamatan": lokasi.get("kecamatan"),
                        "waktu_lokal": cuaca_sekarang.get("local_datetime"),
                        "suhu": cuaca_sekarang.get("t"),
                        "kelembapan": cuaca_sekarang.get("hu"),
                        "deskripsi": cuaca_sekarang.get("weather_desc"),
                        "deskripsi_en": cuaca_sekarang.get("weather_desc_en"),
                        "kecepatan_angin": cuaca_sekarang.get("ws"),
                        "arah_angin": cuaca_sekarang.get("wd"),
                        "tutupan_awan": cuaca_sekarang.get("tcc"),
                        "jarak_pandang": cuaca_sekarang.get("vs_text"),
                    }
            
            if not weather_data:
                weather_data = {"error": "Format data dari BMKG tidak sesuai."}
        else:
            weather_data = {"error": "Gagal terhubung ke server BMKG."}
            
    except requests.RequestException:
        weather_data = {"error": "Terjadi kesalahan jaringan."}

    context = {
        "weather": weather_data
    }

    return render(request, 'weather/weather.html', context)