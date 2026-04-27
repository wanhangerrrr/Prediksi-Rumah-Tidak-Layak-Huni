import joblib
import numpy as np

# Load model dan scaler
model = joblib.load('model_stacking_rtlh_bekasi.pkl')
scaler = joblib.load('scaler_rtlh_bekasi.pkl')

# Definisi Mapping (sesuai app.py)
# Skenario 1: Kondisi Sangat Buruk (Prioritas Tinggi)
# Atap: Seng (0), Lantai: Tanah (2), Dinding: Bambu (1), Sanitasi: Tidak (0), Air: Sungai (2), Pendidikan: Tidak Tamat SD (0), Pangan: 500rb
input_buruk = np.array([[0, 2, 1, 0, 2, 0, 500000]])
input_buruk[:, -1] = scaler.transform(input_buruk[:, -1].reshape(-1, 1)).flatten()

# Skenario 2: Kondisi Sangat Baik (Prioritas Rendah)
# Atap: Genteng (4), Lantai: Keramik (5), Dinding: Tembok (2), Sanitasi: Septik (1), Air: PDAM (5), Pendidikan: S1 (5), Pangan: 5jt
input_baik = np.array([[4, 5, 2, 1, 5, 5, 5000000]])
input_baik[:, -1] = scaler.transform(input_baik[:, -1].reshape(-1, 1)).flatten()

# Prediksi
pred_buruk = model.predict(input_buruk)[0]
pred_baik = model.predict(input_baik)[0]

print(f"HASIL PENGUJIAN MODEL:")
print(f"1. Skenario Kondisi Buruk: {'DIREKOMENDASIKAN (1)' if pred_buruk == 1 else 'TIDAK DIREKOMENDASIKAN (0)'}")
print(f"2. Skenario Kondisi Baik : {'DIREKOMENDASIKAN (1)' if pred_baik == 1 else 'TIDAK DIREKOMENDASIKAN (0)'}")
