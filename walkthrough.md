# Walkthrough: Sistem Prediksi Bantuan Rumah Tidak Layak Huni (Rutilahu)

Proyek ini adalah aplikasi web berbasis **Streamlit** yang dirancang untuk membantu klasifikasi dan prediksi kelayakan penerima bantuan perbaikan rumah (Rutilahu) di wilayah Kabupaten Bekasi menggunakan kecerdasan buatan (*Machine Learning*).

## 🚀 Ringkasan Sistem

Sistem ini mentransformasi proses evaluasi manual menjadi digital yang objektif dan berbasis data. Dengan menggunakan algoritma **Ensemble Learning**, aplikasi ini mampu memprediksi apakah sebuah rumah masuk dalam kategori prioritas bantuan berdasarkan parameter fisik, sanitasi, dan sosial ekonomi.

---

## 🧠 Model Machine Learning

Aplikasi ini didukung oleh model **Stacking Ensemble**, sebuah teknik canggih yang menggabungkan kekuatan beberapa model untuk mencapai akurasi dan stabilitas prediksi yang lebih tinggi:

- **Base Learners (Model Dasar)**:
  - **Random Forest**: Menangani data non-linear dan interaksi antar fitur.
  - **XGBoost**: Mengoptimalkan performa melalui *gradient boosting* yang efisien.
  - **SVM (Support Vector Machine)**: Mencari batas klasifikasi yang optimal.
- **Meta-Learner**:
  - **Logistic Regression**: Bertugas menggabungkan hasil prediksi dari ketiga model di atas untuk memberikan keputusan akhir yang paling akurat.

---

## ✨ Fitur-Fitur Utama Website

Aplikasi ini telah diperbarui dengan desain **Premium Dark Mode** yang elegan dan fungsional:

### 1. Modern UI/UX (Glassmorphism)
- **Tema Gelap Elegan**: Menggunakan palet warna Slate dan Indigo yang nyaman di mata.
- **Efek Glassmorphism**: Komponen kartu menggunakan efek kaca transparan yang modern.
- **Responsive Layout**: Tampilan tetap rapi baik di layar besar maupun laptop.

### 2. Form Input Interaktif & Reaktif
- **Sidebar Terorganisir**: Input dikelompokkan ke dalam kategori (Fisik, Sanitasi, Sosial Ekonomi).
- **Placeholder Logic**: Form diawali dengan status kosong (`-- Pilih --`) untuk memastikan akurasi data.
- **Ringkasan Profil Real-time**: Kartu ringkasan di bagian atas akan terisi secara otomatis saat pengguna memilih data di sidebar.

### 3. Visualisasi Analisis Mendalam
- **Radar Chart Perbandingan**: Membandingkan kondisi rumah input dengan "Profil Layak (Target)" secara visual. Memudahkan identifikasi aspek mana yang paling membutuhkan bantuan.
- **Model Confidence Score**: Menampilkan tingkat kepercayaan model (dalam persentase) terhadap prediksi yang dihasilkan.

### 4. Hasil Prediksi yang Tegas
- **Result Cards**: Kartu hasil berwarna **Emerald Green** untuk rekomendasi positif (Layak Bantu) dan **Rose Red** untuk rekomendasi negatif (Belum Prioritas).
- **Hover Effects**: Komponen interaktif yang memberikan respons visual saat diarahkan kursor.

---

## 🛠️ Alur Kerja Pengguna

1.  **Input Data**: Pengguna mengisi 7 parameter utama di sidebar (Atap, Lantai, Dinding, Sanitasi, Air, Pendidikan, dan Pengeluaran).
2.  **Validasi**: Sistem memastikan tidak ada form yang terlewat. Jika belum lengkap, grafik dan tombol prediksi akan diproteksi.
3.  **Analisis Visual**: Pengguna dapat melihat radar chart untuk membandingkan kualitas rumah secara kualitatif.
4.  **Eksekusi Prediksi**: Klik tombol "Proses Analisis & Prediksi".
5.  **Output**: Model memproses data dan menampilkan hasil rekomendasi beserta skor tingkat kepercayaan.

---

## 💻 Teknologi yang Digunakan

- **Frontend**: Streamlit (Python-based Web Framework).
- **Styling**: Custom CSS (Vanilla) dengan font *Outfit* dari Google Fonts.
- **Data Processing**: Pandas & NumPy.
- **Visualization**: Plotly (Interactive Charts).
- **Machine Learning**: Scikit-learn, XGBoost, Joblib.

---
*© 2026 Dashboard Rutilahu Bekasi • Muhammad Hafiz Fassya*
