import streamlit as st

st.set_page_config(page_title="Dashboard Analisis Review", layout="wide")


import base64

def set_bg(image_file):
    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()
    
    page_bg = f"""
    <style>
    .stApp {{
        background: none;
    }}
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        opacity: 0.2; 
        z-index: -1;
    }}
    </style>
    """
    st.markdown(page_bg, unsafe_allow_html=True)

# PANGGIL FUNGSI
set_bg("bg.jpg")

# ======================
# HEADER
# ======================
st.title("Dashboard Analisis Review Restoran Bolu Meranti")
st.markdown("### Integrasi Data & Analitika Perilaku Customer")

st.write("""
Website ini merupakan hasil proyek analisis data review restoran Bolu Meranti
yang menggabungkan dua mata kuliah:

- **Manajemen Data Besar (MDB)** : Integrasi review (Google Review & Tripadvisor Review) untuk Sentiment Analysis  
- **Analitika Perilaku & Tren (APT)** : Analisis Tren & Behavior Customer berdasarkan Review Tripadvisor  
""")

# ======================
# INFO MODUL
# ======================
st.markdown("##  Modul Analisis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Manajemen Data Besar (MDB)")
    st.write("""
    - Integrasi Review ( Google Review & TripAdvisor )  
    - Analisis sentimen berbasis lexicon 
    - Distribusi sentimen (Positif, Negatif, Netral)  
    """)

with col2:
    st.subheader("Analitika Perilaku & Tren (APT)")
    st.write("""
    - Tren sentimen per bulan  
    - Rata-rata skor sentimen  
    - Top reviewer  
    - Analisis kata & aspek  
    """)

# ======================
# CARA PAKAI
# ======================
st.markdown("Cara Menggunakan")

st.write("""
1. Pilih halaman di sidebar (MDB atau APT)  
2. Pilih file hasil scrapping yang tersedia untuk di cleaning
3. Klik tombol proses cleaning untuk cleaning hasil scrapping
4. Download hasil dari cleaning (jika diperlukan)  
5. Pilih file hasil cleaning yang tersedia untuk di analisis   
4. Klik tombol proses untuk menganalisis
4. Lihat hasil analisis dan visualisasi           
""")

# ======================
# TEAM
# ======================
st.markdown("##  Tim Pengembang")

col1, col2, col3 = st.columns(3)    

with col1:
    st.markdown("**Devin Hernando**")
    st.write("NIM : 03081230076")

with col2:
    st.markdown("**Nicholas Satria Kusuma**")
    st.write("NIM : 03081230005")

with col3:
    st.markdown("**Terry Centrino Fangesturi**")
    st.write("NIM : 03081230030")

# ======================
# FOOTER
# ======================
st.markdown("---")
st.caption("Project UAS - Data Analytics Dashboard ")