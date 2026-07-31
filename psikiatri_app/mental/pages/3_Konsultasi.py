import streamlit as st
import time
from data import PENYAKIT, GEJALA
from fpdf import FPDF

st.set_page_config(page_title="Tes Psikologi", page_icon="🔍", layout="wide")

# --- CUSTOM CSS UNTUK TOMBOL UTAMA ---
st.markdown("""
    <style>
    .stButton>button {
        background: linear-gradient(135deg, #4A5568 0%, #2D3748 100%) !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        border: none !important;
        padding: 12px 24px !important;
        font-weight: bold !important;
        font-size: 16px !important;
        width: 100%;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #2D3748 0%, #1A202C 100%) !important;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    </style>
""", unsafe_allow_html=True)

# --- FUNGSI GENERATE PDF ---
def buat_pdf(hasil_diagnosa):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="Hasil Diagnosis Mandiri MindCheck AI", ln=True, align='C')
    pdf.ln(10)
    pdf.set_font("Arial", size=12)
    
    for kode in hasil_diagnosa:
        p = PENYAKIT[kode]
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(200, 10, txt=f"Terindikasi: {p['nama']}", ln=True)
        pdf.set_font("Arial", size=12)
        pdf.multi_cell(0, 10, txt=f"Definisi: {p['definisi']}")
        pdf.multi_cell(0, 10, txt=f"Solusi: {p['solusi']}")
        pdf.ln(5)
    
    return pdf.output(dest='S').encode('latin-1')

st.title("🔍 Diagnosis Mandiri AI")
st.write("Pilih gejala di bawah ini yang Anda rasakan secara persisten dalam **2 hingga 4 minggu terakhir**.")

st.markdown("### 📋 Centang Gejala Anda:")
col1, col2 = st.columns(2)
gejala_terpilih = []

items_gejala = list(GEJALA.items())
for i, (kode, deskripsi) in enumerate(items_gejala):
    kolom = col1 if i % 2 == 0 else col2
    with kolom:
        if st.checkbox(f"{kode} - {deskripsi}", key=kode):
            gejala_terpilih.append(kode)

# --- ENGINE INFERENSI (FORWARD CHAINING) ---
def jalankan_inferensi(gejala):
    hasil = []
    if all(g in gejala for g in ["G01", "G02"]) and any(g in gejala for g in ["G09", "G10"]): hasil.append("P01")
    if all(g in gejala for g in ["G03", "G04", "G09"]): hasil.append("P02")
    if all(g in gejala for g in ["G05", "G06"]): hasil.append("P03")
    if all(g in gejala for g in ["G07", "G08"]): hasil.append("P04")
    if "G11" in gejala and "G12" in gejala: hasil.append("P05")
    if "G13" in gejala and "G14" in gejala: hasil.append("P06")
    if "G15" in gejala and "G16" in gejala: hasil.append("P07")
    if "G17" in gejala and "G18" in gejala: hasil.append("P08")
    return hasil

st.markdown("---")

submit = st.button("🧠 Jalankan Analisis AI Sekarang")

if submit:
    if not gejala_terpilih:
        st.warning("⚠️ Mohon pilih setidaknya satu gejala untuk memulai diagnosis.")
    else:
        with st.spinner('Sistem sedang menganalisis kecocokan pola gejala...'):
            time.sleep(1.2)
            
        kode_hasil = jalankan_inferensi(gejala_terpilih)
        
        st.markdown("## 📊 Hasil Analisis Kepakaran")
        
        if kode_hasil:
            for kode in kode_hasil:
                p = PENYAKIT[kode]
                with st.status(f"🛑 Terindikasi: {p['nama']}", expanded=True, state="error"):
                    st.markdown(f"**Definisi Klinis:**\n{p['definisi']}")
                    st.markdown(f"**Penjelasan Detail Perilaku:**\n*{p['artikel_lengkap']}*")
                    st.markdown(f"**💡 Langkah Solusi Medis:**\n{p['solusi']}")
            
            # Tombol Unduh PDF
            pdf_data = buat_pdf(kode_hasil)
            st.download_button(
                label="📥 Unduh Hasil Diagnosis (PDF)",
                data=pdf_data,
                file_name="Hasil_Diagnosis_MindCheck.pdf",
                mime="application/pdf"
            )
            
            st.caption("ℹ️ *Disclaimer: Hasil ini merupakan screening awal berbasis aturan (rule-based). Konsultasikan lebih lanjut dengan Psikolog/Psikiater untuk diagnosis resmi.*")
        else:
            st.success("✨ **Hasil:** AI tidak mendeteksi pola klinis dari 8 gangguan utama. Anda mungkin hanya mengalami kelelahan atau stres ringan. Tetap jaga kesehatan mental dan fisik Anda!")