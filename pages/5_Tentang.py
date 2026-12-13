import streamlit as st

from utils import FEATURES


st.set_page_config(
    page_title="Tentang - Deteksi Website Phishing",
    page_icon="ℹ️",
    layout="wide",
)
st.title("Tentang Proyek")

st.subheader("Dataset")
st.write(
    "Proyek menggunakan PhiUSIIL Phishing URL Dataset. Dataset mentah "
    "memiliki 235.795 baris dan 56 kolom. Setelah menghapus URL duplikat "
    "dan kolom FILENAME, dataset bersih memiliki 235.370 baris."
)

st.subheader("Label")
st.write(
    "- `0` = Phishing\n"
    "- `1` = Legitimate"
)

st.subheader("Metode")
st.write(
    "XGBoost digunakan sebagai model utama dan Logistic Regression sebagai "
    "baseline. Data dibagi 80:20 secara stratified dengan random_state 42."
)

st.subheader("20 fitur terpilih")
st.write(", ".join(FEATURES))

st.subheader("Batasan")
st.warning(
    "Aplikasi menerima 20 fitur numerik yang sudah diekstraksi, bukan URL "
    "mentah. Akurasi versi ekstraksi URL otomatis belum diuji."
)
st.write(
    "- Eksperimen menggunakan satu pembagian train/test.\n"
    "- Hasil sangat tinggi perlu ditafsirkan dengan hati-hati.\n"
    "- Validasi eksternal pada dataset lain belum dilakukan.\n"
    "- Model tidak menggantikan pemeriksaan keamanan profesional."
)
