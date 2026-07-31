import streamlit as st
from data import PENYAKIT, GEJALA

st.set_page_config(page_title="Fakta Psikologi", page_icon="📋", layout="wide")

st.title("📚 Ensiklopedia Kesehatan Mental")
st.write("Jelajahi informasi klinis dan indikator gejala yang dianalisis oleh sistem pakar.")

tab1, tab2 = st.tabs(["🧠 Ensiklopedia Gangguan", "📋 Katalog Indikator Gejala"])

with tab1:
    st.markdown("### Daftar Gangguan Mental & Penjelasan Lengkap")
    
    for kode, info in PENYAKIT.items():
        # Menggunakan st.container dengan border=True agar rapi di light/dark mode
        with st.container(border=True):
            st.markdown(f"### 🪐 {info['nama']} `({kode})` ")
            
            # Menggunakan st.markdown standar Streamlit (Aman dari warna font tumpang tindih)
            st.markdown(f"**💡 Definisi Klinis:**\n{info['definisi']}")
            
            # Box khusus untuk artikel edukasi terdalam
            with st.expander("📖 Baca Artikel Edukasi Lengkap & Pola Perilaku"):
                st.write(info['artikel_lengkap'])
                
            st.markdown(f"**🩺 Rekomendasi Medis & Solusi:**\n{info['solusi']}")
            
            st.markdown("**⚠️ Indikator Gejala Terkait:**")
            # Menampilkan badge gejala secara horizontal yang rapi
            gejala_teks = [f"`{g}`" for g in info['gejala_terkait']]
            st.markdown(" | ".join(gejala_teks))
            
        st.markdown("<br>", unsafe_allow_html=True)

with tab2:
    st.markdown("### Katalog Seluruh Parameter Gejala")
    st.write("Daftar kode gejala resmi yang digunakan dalam perhitungan inferensi AI:")
    
    col_g1, col_g2 = st.columns(2)
    items_gejala = list(GEJALA.items())
    
    for i, (k, v) in enumerate(items_gejala):
        target_col = col_g1 if i % 2 == 0 else col_g2
        with target_col:
            # Menggunakan st.chat_message atau st.code untuk efek visual kotak yang aman warna font-nya
            with st.container(border=True):
                st.markdown(f"**Code `{k}`** : {v}")