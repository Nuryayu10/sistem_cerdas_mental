import streamlit as st

st.set_page_config(page_title="Tentang", page_icon="ℹ️")

st.title("ℹ️ Tentang Aplikasi")

st.markdown("""
### Mengapa Kesehatan Mental Penting?
Kesehatan mental adalah bagian integral dari kesehatan tubuh secara keseluruhan. Gangguan mental bukanlah tanda kelemahan, melainkan kondisi medis yang perlu penanganan yang tepat, sama halnya dengan penyakit fisik seperti diabetes atau hipertensi.
""")

with st.expander("Apa itu Sistem Pakar (Expert System)?"):
    st.write("""
    Aplikasi ini menggunakan metode **Forward Chaining**. 
    Sistem bekerja dengan mencocokkan fakta gejala yang Anda pilih (input) 
    dengan basis pengetahuan (dataset) yang sudah diatur.
    Ini membantu memberikan kesimpulan logis berdasarkan pola gejala yang paling cocok.
    """)

st.markdown("---")
st.write("Aplikasi ini dibuat sebagai sarana edukasi dan deteksi awal (screening) untuk membantu masyarakat lebih sadar akan kesehatan mental.")
st.caption("Versi Aplikasi: 1.0.0 | Fokus: Kesehatan Mental & Deteksi Dini")