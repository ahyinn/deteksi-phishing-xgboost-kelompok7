from pathlib import Path

import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parent
FIGURES = ROOT / "reports" / "figures"
TABLES = ROOT / "reports" / "tables"


st.set_page_config(
    page_title="Deteksi Website Phishing",
    page_icon="🛡️",
    layout="wide",
)

st.title("Deteksi Website Phishing")
st.caption(
    "Dashboard eksperimen dan demo prediksi berbasis 20 fitur numerik."
)

st.info(
    "Aplikasi ini menerima fitur numerik yang sudah diekstraksi, "
    "bukan URL mentah."
)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Dataset awal", "235.795 baris")
col2.metric("Dataset bersih", "235.370 baris")
col3.metric("Fitur numerik", "50")
col4.metric("Fitur terpilih", "20")

st.subheader("Ringkasan proyek")
st.write(
    "Proyek ini membandingkan XGBoost dan Logistic Regression untuk "
    "mendeteksi website phishing pada dataset PhiUSIIL. Recall phishing "
    "digunakan sebagai metrik utama karena kegagalan mendeteksi phishing "
    "memiliki risiko lebih besar daripada alarm palsu."
)

comparison = pd.read_csv(TABLES / "perbandingan_model.csv")
best = comparison.set_index("skenario").loc["B_XGB_semua"]

metric1, metric2, metric3, metric4 = st.columns(4)
metric1.metric("Recall phishing", f"{best['recall_phishing']:.4%}")
metric2.metric("Precision phishing", f"{best['precision_phishing']:.4%}")
metric3.metric("F1 phishing", f"{best['f1_phishing']:.4%}")
metric4.metric("ROC-AUC", f"{best['roc_auc']:.4%}")

st.subheader("Navigasi")
st.write(
    "Gunakan menu di sidebar untuk membuka halaman prediksi, perbandingan "
    "model, analisis data, analisis kesalahan, dan informasi metode."
)

st.image(FIGURES / "distribusi_kelas.png", caption="Distribusi kelas dataset")
