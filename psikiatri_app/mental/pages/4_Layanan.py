import streamlit as st

st.set_page_config(page_title="Layanan Bantuan", page_icon="🏥")

st.title("🏥 Layanan Bantuan Profesional")
st.write("Jangan hadapi ini sendirian. Berikut adalah langkah bantuan yang bisa Anda ambil:")

with st.container(border=True):
    st.subheader("1. Konsultasi Psikolog/Psikiater")
    st.markdown("""
    * **Rumah Sakit Umum:** Cari poli spesialis Kedokteran Jiwa.
    * **Puskesmas:** Beberapa Puskesmas di kota besar kini menyediakan layanan kesehatan mental.
    * **Aplikasi Telekonsultasi:** Anda bisa menggunakan platform seperti Halodoc atau Alodokter untuk konsultasi online.
    """)

with st.container(border=True):
    st.subheader("2. Hotline Darurat")
    st.info("Jika Anda dalam situasi krisis, segera hubungi:")
    st.markdown("""
    * **Halo Kemenkes:** 1500-567
    * **Layanan Kesehatan Jiwa (Pijar Psikologi):** Cek website resmi mereka untuk layanan curhat gratis.
    """)

st.warning("Penting: Jika Anda memiliki pikiran untuk menyakiti diri sendiri, segera pergi ke Unit Gawat Darurat (UGD) rumah sakit terdekat atau hubungi layanan darurat 112.")