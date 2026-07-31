import streamlit as st

st.set_page_config(
    page_title="MindCheck AI", 
    page_icon="✨", 
    layout="wide"
)

# Judul Utama
st.title("✨ Selamat Datang di MindCheck AI")

# Hero Section
st.markdown("""
Aplikasi sistem pakar untuk edukasi dan deteksi dini kesehatan mental.
Kami membantu Anda mengenali pola gejala secara mandiri menggunakan metode **Forward Chaining**.
""")

st.image("https://images.unsplash.com/photo-1499209974431-9dddcece7f88?q=80&w=2000&auto=format&fit=crop")

st.success("Silakan pilih menu di **Sidebar sebelah kiri** untuk memulai.")

# Grid Informasi
col1, col2 = st.columns(2)
with col1:
    st.subheader("📋 Apa yang bisa dilakukan?")
    st.markdown("""
    * **Edukasi:** Membaca fakta-fakta klinis kesehatan mental.
    * **Konsultasi:** Melakukan tes deteksi dini gejala.
    * **Layanan:** Mengetahui kontak bantuan profesional.
    """)
with col2:
    st.subheader("💡 Catatan Penting")
    st.info("Aplikasi ini bersifat sebagai screening awal. Hasil diagnosis **bukan pengganti** konsultasi medis resmi oleh dokter atau psikiater.")

st.markdown("---")
st.caption("Dikembangkan untuk tujuan edukasi kesehatan mental.")