import joblib
import numpy as np

model = joblib.load('model_stacking_rtlh_bekasi.pkl')
scaler = joblib.load('scaler_rtlh_bekasi.pkl')

def test_prediction(atap, lantai, dinding, sanitasi, air, pendidikan, pangan):
    pangan_scaled = scaler.transform(np.array([[pangan]]))[0][0]
    input_data = np.array([[atap, lantai, dinding, sanitasi, air, pendidikan, pangan_scaled]])
    return model.predict(input_data)[0]

print("--- EKSPERIMEN PEMETAAN ---")

# Eksperimen 1: Asumsi Urutan Berdasarkan List User (Seng=0, Rumbia=1, dst)
print("\nUji 1: Asumsi Urutan List User")
# Buruk: Seng(0), Tanah(2), Bambu(1), Tidak(0), Sungai(2), Tidak Sekolah(0), Pangan(500rb)
res1_buruk = test_prediction(0, 2, 1, 0, 2, 0, 500000)
# Baik: Genteng(4), Keramik(5), Tembok(2), Septik(1), PDAM(5), S1(5), Pangan(5jt)
res1_baik = test_prediction(4, 5, 2, 1, 5, 5, 5000000)
print(f"Buruk -> {res1_buruk}, Baik -> {res1_baik}")

# Eksperimen 2: Asumsi Urutan Alfabetis (Default LabelEncoder)
# Atap: Asbes(0), Beton(1), Genteng(2), Kayu(3), Rumbia(4), Seng(5)
# Lantai: Kayu(0), Keramik(1), Marmer(2), Semen(3), Tanah(4), Ubin(5)
# Dinding: Anyaman(0), Bambu(1), Kayu(2), Seng(3), Tembok(4)
print("\nUji 2: Asumsi Urutan Alfabetis")
# Buruk: Seng(5), Tanah(4), Bambu(1), Tidak(0), Sungai(2), Tidak Sekolah(0), Pangan(500rb)
res2_buruk = test_prediction(5, 4, 1, 0, 2, 0, 500000)
# Baik: Genteng(2), Keramik(1), Tembok(4), Septik(1), PDAM(5), S1(5), Pangan(5jt)
res2_baik = test_prediction(2, 1, 4, 1, 5, 5, 5000000)
print(f"Buruk -> {res2_buruk}, Baik -> {res2_baik}")
