# ==================================================
# TAHAP: INSTALASI DEPENDENSI
# ==================================================
# Salin dan jalankan kode ini di sel pertama Colab Anda
"""
!pip install streamlit -q
!pip install plotly -q
!pip install xgboost -q
!npm install -g localtunnel
"""

# ==================================================
# TAHAP: MENJALANKAN APLIKASI DI BACKGROUND
# ==================================================
# Salin dan jalankan kode ini di sel kedua
"""
import subprocess
# Menjalankan streamlit di latar belakang
p = subprocess.Popen(['streamlit', 'run', 'app.py'])
"""

# ==================================================
# TAHAP: EKSPOS URL PUBLIK (LOCALTUNNEL)
# ==================================================
# Salin dan jalankan kode ini di sel ketiga
"""
# Mendapatkan IP Endpoint untuk LocalTunnel
import urllib
print("IP Endpoint Anda (Masukkan ini saat diminta di halaman LocalTunnel):")
print(urllib.request.urlopen('https://ipv4.icanhazip.com').read().decode('utf8').strip())

# Menjalankan LocalTunnel
!npx localtunnel --port 8501
"""

# INSTRUKSI PENGGUNAAN:
# 1. Pastikan file 'app.py', 'model_stacking_rtlh_bekasi.pkl', dan 'scaler_rtlh_bekasi.pkl' 
#    sudah diunggah ke folder utama Google Colab.
# 2. Jalankan sel instalasi.
# 3. Jalankan aplikasi.
# 4. Klik link yang muncul dari 'npx localtunnel'.
# 5. Masukkan IP Endpoint yang muncul di atas ke kolom 'Tunnel Password' di halaman tersebut.
