import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.graph_objects as go
from PIL import Image
import os
import joblib

# ==================================================
# TAHAP 1: KONFIGURASI HALAMAN & CSS KUSTOM
# ==================================================

st.set_page_config(
    page_title="Sistem Prediksi Bantuan Rumah Tidak Layak Huni",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Injeksi CSS Kustom untuk tampilan Modern, Dark Mode, & Premium
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&display=swap');

    :root {
        --primary: #6366f1;
        --primary-glow: rgba(99, 102, 241, 0.5);
        --success: #10b981;
        --success-glow: rgba(16, 185, 129, 0.5);
        --error: #f43f5e;
        --error-glow: rgba(244, 63, 94, 0.5);
        --bg-dark: #0f172a;
        --card-bg: rgba(30, 41, 59, 0.7);
        --text-main: #f8fafc;
        --text-muted: #94a3b8;
    }

    /* Global Styles */
    .main {
        background-color: var(--bg-dark);
        color: var(--text-main);
    }

    [data-testid="stAppViewContainer"] {
        background: radial-gradient(circle at top right, #1e1b4b, #0f172a);
    }

    html, body, [class*="css"], .stMarkdown {
        font-family: 'Outfit', sans-serif !important;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: rgba(15, 23, 42, 0.95);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Glassmorphism Cards */
    .glass-card {
        background: var(--card-bg);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 24px;
        padding: 25px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-bottom: 20px;
    }

    .stat-card {
        padding: 18px 10px;
        border-radius: 20px;
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: center;
        transition: all 0.3s ease;
    }

    .stat-card:hover {
        background: rgba(255, 255, 255, 0.07);
        border-color: var(--primary);
        transform: translateY(-2px);
    }

    .stat-label {
        font-size: 0.7rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 8px;
        font-weight: 600;
    }

    .stat-value {
        font-size: 0.95rem;
        font-weight: 700;
        color: var(--text-main);
        line-height: 1.2;
    }

    /* Prediction Result Cards */
    .res-card {
        padding: 30px 20px;
        border-radius: 24px;
        text-align: center;
        position: relative;
        overflow: hidden;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }

    .res-card:hover {
        transform: translateY(-10px);
    }

    .res-yes {
        background: linear-gradient(135deg, #059669 0%, #10b981 100%);
        box-shadow: 0 0 30px var(--success-glow);
    }

    .res-no {
        background: linear-gradient(135deg, #e11d48 0%, #fb7185 100%);
        box-shadow: 0 0 30px var(--error-glow);
    }

    .res-title {
        font-size: 1.6rem;
        font-weight: 800;
        margin: 0;
        color: white;
        text-shadow: 0 2px 10px rgba(0,0,0,0.2);
        line-height: 1.1;
    }

    .res-subtitle {
        font-size: 1.1rem;
        opacity: 0.9;
        margin-top: 10px;
        color: white;
    }

    /* Headers & Typography */
    .hero-title {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(to right, #fff, #94a3b8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
        line-height: 1.2;
    }

    .hero-subtitle {
        font-size: 1.1rem;
        color: var(--text-muted);
        margin-bottom: 1.5rem;
        font-weight: 400;
        max-width: 800px;
    }

    /* Badges */
    .badge-container {
        display: flex;
        gap: 10px;
        margin-bottom: 25px;
        flex-wrap: wrap;
    }

    .badge {
        padding: 4px 12px;
        border-radius: 50px;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        text-transform: uppercase;
        background: rgba(99, 102, 241, 0.15);
        color: #818cf8;
        border: 1px solid rgba(99, 102, 241, 0.3);
    }

    /* Explainability & Info Cards */
    .explain-card {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 16px;
        padding: 15px;
        border-left: 4px solid var(--primary);
        margin-bottom: 10px;
    }

    .info-banner {
        background: rgba(16, 185, 129, 0.05);
        border: 1px solid rgba(16, 185, 129, 0.2);
        padding: 15px;
        border-radius: 12px;
        color: #10b981;
        font-size: 0.9rem;
        margin-top: 20px;
    }

    /* Result Badges */
    .res-badge {
        display: inline-block;
        padding: 5px 15px;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 700;
        margin-bottom: 15px;
        background: rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(5px);
    }

    /* Hide Streamlit components more robustly */
    [data-testid="stHeader"] {display: none !important;}
    [data-testid="stFooter"] {display: none !important;}
    [data-testid="stDecoration"] {display: none !important;}
    [data-testid="stSidebarSearchWidget"] {display: none !important;}
    #MainMenu {display: none !important;}
    footer {display: none !important;}
    header {display: none !important;}

    /* Style the sidebar button */
    .stButton > button {
        background: linear-gradient(90deg, #4f46e5, #6366f1);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.8rem 1.5rem;
        font-weight: 700;
        font-size: 1rem;
        transition: all 0.3s ease;
        width: 100%;
        box-shadow: 0 4px 15px rgba(79, 70, 229, 0.4);
        margin-top: 20px;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(79, 70, 229, 0.6);
        border: none;
        color: white;
    }

    /* Custom Scrollbar */
    ::-webkit-scrollbar { width: 8px; }
    ::-webkit-scrollbar-track { background: #0f172a; }
    ::-webkit-scrollbar-thumb { background: #334155; border-radius: 10px; }
    </style>
""", unsafe_allow_html=True)

# ==================================================
# TAHAP 2: PEMETAAN DATA (LABEL ENCODER MAPPING)
# ==================================================

# Mapping dilakukan sesuai urutan alfabetis (Standar LabelEncoder scikit-learn)
mapping_atap = {
    'Asbes': 0, 'Beton': 1, 'Genteng': 2, 'Kayu/Sirap': 3, 'Rumbia/Jerami': 4, 'Seng': 5
}
mapping_lantai = {
    'Kayu/Papan': 0, 'Keramik': 1, 'Marmer/Granit': 2, 'Semen/Bata merah': 3, 'Tanah': 4, 'Ubin/Tegel': 5
}
mapping_dinding = {
    'Anyaman Bambu': 0, 'Bambu': 1, 'Kayu/Papan': 2, 'Seng': 3, 'Tembok/Bata': 4
}
mapping_sanitasi = {
    'Bersama Tetangga': 0, 'Memiliki (Cubluk/Lubang Tanah)': 1, 'Memiliki (Tangki Septik)': 2, 'Tidak Memiliki': 3
}
mapping_air = {
    'Air Hujan': 0, 'Air Sungai/Tidak Terlindung': 1, 'Mata Air Terlindung': 2, 'PDAM/Leding': 3, 'Sumur Bor/Pompa': 4, 'Sumur Terlindung': 5
}
mapping_pendidikan = {
    'D1/D2/D3': 0, 'S1/S2/S3': 1, 'SD/Sederajat': 2, 'SMA/Sederajat': 3, 'SMP/Sederajat': 4, 'Tidak Sekolah/Tidak Tamat SD': 5
}

# ==================================================
# TAHAP 3: LOADING MODEL & SCALER
# ==================================================

def load_models():
    # Mendapatkan direktori tempat script ini berada
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    model_path = os.path.join(base_dir, 'model_stacking_rtlh_bekasi.pkl')
    scaler_path = os.path.join(base_dir, 'scaler_rtlh_bekasi.pkl')
    
    try:
        # Memastikan file ada sebelum dibuka
        if not os.path.exists(model_path) or not os.path.exists(scaler_path):
            st.error(f"⚠️ File model tidak ditemukan di: {base_dir}")
            return None, None
            
        # Percobaan 1: Menggunakan Pickle Standar
        try:
            with open(model_path, 'rb') as f:
                model = pickle.load(f)
            with open(scaler_path, 'rb') as f:
                scaler = pickle.load(f)
        except:
            # Percobaan 2: Menggunakan Joblib (Seringkali file .pkl sklearn menggunakan ini)
            model = joblib.load(model_path)
            scaler = joblib.load(scaler_path)
            
        return model, scaler
    except Exception as e:
        st.error(f"❌ Error saat memuat model: {str(e)}")
        st.info("Saran: Pastikan file .pkl tidak rusak dan versi library sklearn sama dengan saat melatih model.")
        return None, None

model, scaler = load_models()

# ==================================================
# TAHAP 4: INTERFACE PENGGUNA (SIDEBAR & INPUT)
# ==================================================

st.sidebar.markdown("""
    <div style="text-align: center; margin-bottom: 20px;">
        <h2 style="color: white; margin-bottom: 0;">🏠 Rumah Tidak Layak Huni Form</h2>
        <p style="color: #94a3b8; font-size: 0.9rem;">Prediksi RUTILAHU</p>
    </div>
""", unsafe_allow_html=True)

with st.sidebar.container():
    st.markdown("### 🏗️ Kondisi Fisik")
    options_atap = ["-- Pilih Atap --"] + list(mapping_atap.keys())
    input_atap = st.selectbox("Material Atap", options_atap, help="Pilih jenis material atap bangunan utama.")
    
    options_lantai = ["-- Pilih Lantai --"] + list(mapping_lantai.keys())
    input_lantai = st.selectbox("Material Lantai", options_lantai, help="Pilih jenis material lantai terluas.")
    
    options_dinding = ["-- Pilih Dinding --"] + list(mapping_dinding.keys())
    input_dinding = st.selectbox("Material Dinding", options_dinding, help="Pilih jenis material dinding utama.")
    
    st.markdown("### 💧 Fasilitas Dasar")
    options_sanitasi = ["-- Pilih Sanitasi --"] + list(mapping_sanitasi.keys())
    input_sanitasi = st.selectbox("Akses Sanitasi", options_sanitasi, help="Status kepemilikan dan penggunaan fasilitas sanitasi.")
    
    options_air = ["-- Pilih Sumber Air --"] + list(mapping_air.keys())
    input_air = st.selectbox("Sumber Air", options_air, help="Sumber utama air untuk minum/memasak.")
    
    st.markdown("### 👥 Sosial Ekonomi")
    options_pendidikan = ["-- Pilih Pendidikan --"] + list(mapping_pendidikan.keys())
    input_pendidikan = st.selectbox("Pendidikan Terakhir KK", options_pendidikan, help="Jenjang pendidikan formal tertinggi yang diselesaikan Kepala Keluarga.")
    
    input_pangan = st.number_input("Pengeluaran Pangan (IDR/Bulan)", min_value=0, value=0, step=50000, help="Rata-rata pengeluaran pangan rumah tangga dalam satu bulan.")

st.sidebar.markdown("<br>", unsafe_allow_html=True)

# ==================================================
# TAHAP 5: LOGIKA PREPROCESSING & VISUALISASI
# ==================================================

if model is not None and scaler is not None:
    # Cek apakah semua form sudah diisi (bukan placeholder)
    is_filled = all([
        input_atap != "-- Pilih Atap --",
        input_lantai != "-- Pilih Lantai --",
        input_dinding != "-- Pilih Dinding --",
        input_sanitasi != "-- Pilih Sanitasi --",
        input_air != "-- Pilih Sumber Air --",
        input_pendidikan != "-- Pilih Pendidikan --",
        input_pangan > 0
    ])

    if is_filled:
        # Mengonversi input teks ke nilai numerik menggunakan dictionary mapping
        val_atap = mapping_atap[input_atap]
        val_lantai = mapping_lantai[input_lantai]
        val_dinding = mapping_dinding[input_dinding]
        val_sanitasi = mapping_sanitasi[input_sanitasi]
        val_air = mapping_air[input_air]
        val_pendidikan = mapping_pendidikan[input_pendidikan]

        # Menyiapkan data numerik untuk scaling
        pangan_array = np.array([[input_pangan]])
        # Melakukan transformasi scaling pada data pengeluaran pangan
        val_pangan_scaled = scaler.transform(pangan_array)[0][0]

        # Menggabungkan semua fitur menjadi satu array untuk input model
        input_final = np.array([[val_atap, val_lantai, val_dinding, val_sanitasi, val_air, val_pendidikan, val_pangan_scaled]])
    else:
        # Nilai default jika belum diisi lengkap (untuk radar chart agar tidak error)
        input_final = None

    # Header Utama dengan Branding Modern
    st.markdown("""
        <div style="margin-top: -50px; margin-bottom: 30px;">
            <h1 class="hero-title">Rutilahu <span class="gradient-text">Insight</span></h1>
            <p class="hero-subtitle">Sistem Pendukung Keputusan Bantuan Rehabilitasi Rumah Tidak Layak Huni Berbasis Stacking Ensemble Learning</p>
        </div>
    """, unsafe_allow_html=True)

    # Row 1: Quick Summary Cards (Visual Representation of Inputs)
    st.markdown('<p style="font-weight: 600; color: #94a3b8; margin-bottom: 15px; letter-spacing: 1px;">🔍 RINGKASAN PROFIL RUMAH</p>', unsafe_allow_html=True)
    
    # Helper untuk menampilkan teks placeholder
    def get_val(val, placeholder):
        return val if "Pilih" not in val else "-"

    # Grid layout: 4 cards in first row, 3 in second row for better spacing
    row1_col1, row1_col2, row1_col3, row1_col4 = st.columns(4)
    with row1_col1:
        st.markdown(f'<div class="stat-card"><div class="stat-label">Atap</div><div class="stat-value">{get_val(input_atap, "-")}</div></div>', unsafe_allow_html=True)
    with row1_col2:
        st.markdown(f'<div class="stat-card"><div class="stat-label">Lantai</div><div class="stat-value">{get_val(input_lantai, "-")}</div></div>', unsafe_allow_html=True)
    with row1_col3:
        st.markdown(f'<div class="stat-card"><div class="stat-label">Dinding</div><div class="stat-value">{get_val(input_dinding, "-")}</div></div>', unsafe_allow_html=True)
    with row1_col4:
        st.markdown(f'<div class="stat-card"><div class="stat-label">Sanitasi</div><div class="stat-value">{get_val(input_sanitasi, "-")}</div></div>', unsafe_allow_html=True)

    st.markdown('<div style="margin-top: 15px;"></div>', unsafe_allow_html=True)
    
    row2_col1, row2_col2, row2_col3 = st.columns(3)
    with row2_col1:
        st.markdown(f'<div class="stat-card"><div class="stat-label">Sumber Air</div><div class="stat-value">{get_val(input_air, "-")}</div></div>', unsafe_allow_html=True)
    with row2_col2:
        st.markdown(f'<div class="stat-card"><div class="stat-label">Pendidikan KK</div><div class="stat-value">{get_val(input_pendidikan, "-")}</div></div>', unsafe_allow_html=True)
    with row2_col3:
        if input_pangan > 0:
            formatted_pangan = f"Rp {input_pangan:,.0f}".replace(",", ".")
        else:
            formatted_pangan = "-"
        st.markdown(f'<div class="stat-card"><div class="stat-label">Pengeluaran Pangan</div><div class="stat-value">{formatted_pangan}</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Row 2: Main Content (Chart & Result)
    col1, col2 = st.columns([1.3, 1])

    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('### 📊 Perbandingan Kualitas Rumah')
        st.markdown('<p style="color: #94a3b8; font-size: 0.9rem; margin-top: -10px;">Visualisasi radar membandingkan input dengan standar rumah layak.</p>', unsafe_allow_html=True)
        
        if input_final is not None:
            categories = ['Atap', 'Lantai', 'Dinding', 'Sanitasi', 'Sumber Air', 'Pendidikan KK']
            
            # Skor input user (di-normalisasi ke 0-1) - LOGIC PRESERVED
            input_scores = [
                val_atap/max(mapping_atap.values()), 
                val_lantai/max(mapping_lantai.values()), 
                val_dinding/max(mapping_dinding.values()), 
                val_sanitasi/max(mapping_sanitasi.values()), 
                val_air/max(mapping_air.values()),
                val_pendidikan/max(mapping_pendidikan.values())
            ]
            
            layak_scores = [0.8, 0.9, 0.8, 0.7, 0.8, 0.6]

            fig = go.Figure()
            fig.add_trace(go.Scatterpolar(
                r=input_scores, 
                theta=categories, 
                fill='toself', 
                name='Data Input', 
                line_color='#6366f1',
                fillcolor='rgba(99, 102, 241, 0.3)'
            ))
            fig.add_trace(go.Scatterpolar(
                r=layak_scores, 
                theta=categories, 
                fill='toself', 
                name='Profil Layak (Target)', 
                line_color='#10b981',
                fillcolor='rgba(16, 185, 129, 0.1)',
                opacity=0.5
            ))

            fig.update_layout(
                polar=dict(
                    radialaxis=dict(visible=True, range=[0, 1], color='#94a3b8', gridcolor='rgba(255,255,255,0.1)'),
                    angularaxis=dict(color='#94a3b8', gridcolor='rgba(255,255,255,0.1)'),
                    bgcolor='rgba(0,0,0,0)'
                ),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                showlegend=True,
                legend=dict(font=dict(color='#f8fafc')),
                margin=dict(l=60, r=60, t=20, b=20),
                height=400
            )
            st.plotly_chart(fig, use_container_width=True)

            # Explainability Panel (Moved below chart)
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("### 💡 Alasan Prediksi (Interpretasi)")
            
            reasons = []
            if input_lantai in ['Tanah', 'Kayu/Papan']:
                reasons.append(("🏠 Fisik", f"Kondisi lantai {input_lantai} meningkatkan indikasi kerentanan struktural."))
            if input_atap in ['Rumbia/Jerami', 'Kayu/Sirap', 'Asbes']:
                reasons.append(("🛡️ Fisik", f"Material atap {input_atap} menunjukkan risiko keamanan bangunan."))
            if input_sanitasi in ['Tidak Memiliki', 'Bersama Tetangga']:
                reasons.append(("💧 Sanitasi", f"Keterbatasan akses sanitasi ({input_sanitasi}) menjadi faktor risiko kesehatan utama."))
            if input_air in ['Air Sungai/Tidak Terlindung', 'Air Hujan']:
                reasons.append(("🌊 Air Bersih", f"Sumber air ({input_air}) tidak memenuhi standar kesehatan dasar."))
            if input_pangan > 0 and input_pangan < 800000:
                reasons.append(("💰 Ekonomi", "Kapasitas ekonomi rendah meningkatkan prioritas bantuan sosial."))
            if input_pendidikan in ['Tidak Sekolah/Tidak Tamat SD', 'SD/Sederajat']:
                reasons.append(("👥 Sosial", f"Indikator pendidikan ({input_pendidikan}) memperkuat profil kerentanan sosial."))

            # Display top 3 reasons
            for icon, text in reasons[:3]:
                st.markdown(f"""
                    <div class="explain-card">
                        <span style="font-weight: 700; color: #818cf8; font-size: 0.8rem;">{icon}</span>
                        <p style="margin: 5px 0 0 0; font-size: 0.9rem; color: #f1f5f9;">{text}</p>
                    </div>
                """, unsafe_allow_html=True)
            
            if not reasons:
                st.markdown("<p style='color: #64748b; font-size: 0.9rem;'>Kondisi rumah memenuhi standar kelayakan dasar di sebagian besar variabel.</p>", unsafe_allow_html=True)

        else:
            st.markdown("""
                <div style="text-align: center; padding: 100px 0;">
                    <p style="color: #475569;">Radar chart & analisis akan muncul setelah semua data diisi.</p>
                </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
else:
    st.error("⚠️ Sistem belum siap. Mohon pastikan file model dan scaler tersedia di direktori proyek.")
    st.stop()

# ==================================================
# TAHAP 7: LOGIKA PREDIKSI & OUTPUT
# ==================================================

with col2:
    st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
    st.markdown('### Hasil Analisis Model')
    
    # Trigger Prediksi dari Sidebar
    if st.sidebar.button("✨ Proses Analisis & Prediksi", use_container_width=True):
        if is_filled and input_final is not None:
            # LOGIC PRESERVED
            prediction = model.predict(input_final)[0]
            try:
                prob = model.predict_proba(input_final)[0]
                confidence = max(prob) * 100
            except:
                confidence = None

            if prediction == 1: # Asumsi 1 = Layak Bantu
                st.markdown(f"""
                    <div class="res-card res-yes">
                        <div class="res-badge">PRIORITAS BANTUAN</div>
                        <h2 class="res-title">DIREKOMENDASIKAN</h2>
                        <p class="res-subtitle">Rumah tangga ini termasuk prioritas penerima bantuan Rutilahu.</p>
                        <div style="margin: 20px 0; border-top: 1px solid rgba(255,255,255,0.3);"></div>
                        <p style="font-size: 0.95rem; color: white; opacity: 0.9;">
                            Berdasarkan analisis algoritma <b>Stacking Ensemble</b>, kondisi rumah memenuhi kriteria kerentanan tinggi untuk mendapatkan bantuan rehabilitasi fisik.
                        </p>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div class="res-card res-no">
                        <div class="res-badge">PERLU VERIFIKASI LANJUTAN</div>
                        <h2 class="res-title">BELUM DIREKOMENDASIKAN</h2>
                        <p class="res-subtitle">Rumah tangga ini belum masuk prioritas utama penerima bantuan.</p>
                        <div style="margin: 20px 0; border-top: 1px solid rgba(255,255,255,0.3);"></div>
                        <p style="font-size: 0.95rem; color: white; opacity: 0.9;">
                            Kondisi rumah saat ini dinilai masih berada di atas ambang batas kelayakan minimum dibandingkan dengan data target prioritas lainnya.
                        </p>
                    </div>
                """, unsafe_allow_html=True)
            
            # Confidence Section with Interpretation
            if confidence:
                if confidence >= 85:
                    conf_text = "Model sangat yakin terhadap hasil prediksi."
                    conf_color = "#10b981"
                elif confidence >= 70:
                    conf_text = "Model cukup yakin, namun tetap disarankan validasi lapangan."
                    conf_color = "#f59e0b"
                else:
                    conf_text = "Model kurang yakin, perlu verifikasi manual lebih lanjut."
                    conf_color = "#f43f5e"

                st.markdown(f"""
                    <div style="margin-top: 15px; padding: 20px; border-radius: 16px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.05);">
                        <div style="display: flex; justify-content: space-between; margin-bottom: 10px;">
                            <span style="color: #94a3b8; font-size: 0.9rem;">Model Confidence</span>
                            <span style="color: {conf_color}; font-weight: 700;">{confidence:.2f}%</span>
                        </div>
                        <div style="height: 6px; width: 100%; background: rgba(255,255,255,0.1); border-radius: 10px; overflow: hidden;">
                            <div style="height: 100%; width: {confidence}%; background: {conf_color};"></div>
                        </div>
                        <p style="margin-top: 12px; font-size: 0.85rem; color: {conf_color}; font-style: italic;">{conf_text}</p>
                    </div>
                """, unsafe_allow_html=True)

        else:
            st.error("Mohon lengkapi seluruh data di sidebar sebelum melakukan prediksi.")
    else:
        st.markdown("""
            <div class="glass-card" style="text-align: center; border-style: dashed; border-width: 2px; background: transparent; opacity: 0.7;">
                <p style="color: #94a3b8; margin: 40px 0;">
                    Klik tombol <b>'Proses Analisis & Prediksi'</b> di sidebar untuk memulai evaluasi teknis kelayakan bantuan.
                </p>
            </div>
        """, unsafe_allow_html=True)

    # Informasi Tambahan (Insight Statistik)
    with st.expander("ℹ️ Metodologi & Performa Model"):
        st.markdown("""
            <div style="font-size: 0.9rem; color: #94a3b8;">
                <p><b>Arsitektur Model: Stacking Ensemble Learning</b></p>
                Sistem ini mengintegrasikan beberapa algoritma <i>Machine Learning</i> untuk meningkatkan akurasi:
                <ul style="margin-top: 10px;">
                    <li><b>Base Learners:</b> Random Forest, XGBoost, SVM</li>
                    <li><b>Meta-Learner:</b> Logistic Regression</li>
                </ul>
                
                <div class="info-banner">
                    <b>🎯 Fokus Metrik: Recall</b><br>
                    Recall diprioritaskan untuk meminimalkan <i>Exclusion Error</i> (warga layak yang tidak terdeteksi), memastikan bantuan tepat sasaran sesuai target kebijakan.
                </div>
                
                <p style="margin-top: 15px;"><i>Catatan: Performa model diukur menggunakan dataset validasi historis dari wilayah Kabupaten Bekasi.</i></p>
            </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
    <div style="text-align: center; padding: 20px; border-top: 1px solid rgba(255,255,255,0.05);">
        <p style="color: #475569; font-size: 0.85rem;">
            © 2026 Dashboard Rutilahu Bekasi • Muhammad Hafiz Fassya
        </p>
    </div>
""", unsafe_allow_html=True)
