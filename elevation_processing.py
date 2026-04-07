import requests  # untuk mengakses API
import pandas as pd  # untuk mengolah data
import time  # untuk memberi jeda request

# Membaca data dari file Excel
df = pd.read_excel("Stasiun Cuaca.xlsx")

# Menentukan nama kolom latitude dan longitude
lat_col = "LAT"
lon_col = "LON"

# Fungsi untuk mengambil elevasi dari API
def get_elevation(lat, lon):
    try:
        # Membuat URL API dengan parameter latitude dan longitude
        url = f"https://api.open-elevation.com/api/v1/lookup?locations={lat},{lon}"
        
        # Mengirim request ke API
        response = requests.get(url)
        
        # Jika request berhasil
        if response.status_code == 200:
            # Mengambil nilai elevasi dari response JSON
            return response.json()['results'][0]['elevation']
        else:
            return None
    except:
        # Jika terjadi error (misal koneksi gagal)
        return None

# Fungsi untuk klasifikasi jenis dataran berdasarkan elevasi
def classify_elevation(elev):
    if elev is None:
        return "Unknown"
    elif elev <= 200:
        return "Dataran Rendah"
    elif elev <= 500:
        return "Dataran Sedang"
    elif elev <= 1500:
        return "Dataran Tinggi"
    else:
        return "Pegunungan"

# Menyimpan hasil elevasi dan klasifikasi
elevations = []
classifications = []

# Looping untuk setiap baris data
for i, row in df.iterrows():
    lat, lon = row[lat_col], row[lon_col]  # ambil koordinat
    
    elev = get_elevation(lat, lon)  # ambil elevasi dari API
    klasifikasi = classify_elevation(elev)  # klasifikasi dataran
    
    # Menampilkan hasil di console
    print(f"{row[lat_col]}, {row[lon_col]} -> Elev: {elev} m → {klasifikasi}")
    
    # Menyimpan hasil ke list
    elevations.append(elev)
    classifications.append(klasifikasi)
    
    # Delay 1 detik untuk menghindari limit API
    time.sleep(1)

# Menambahkan hasil ke DataFrame
df["Elevasi (m)"] = elevations
df["Klasifikasi Dataran"] = classifications

# (Opsional) Simpan ke Excel
df.to_excel("Hasil_Klasifikasi.xlsx", index=False)
