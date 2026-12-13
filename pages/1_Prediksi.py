import streamlit as st

from utils import MODEL_FILES, csv_prediction, load_model, manual_prediction


st.set_page_config(
    page_title="Prediksi - Deteksi Website Phishing",
    page_icon="🔎",
    layout="wide",
)
st.title("Prediksi")
st.caption("Pilih model dan lakukan prediksi manual atau melalui CSV.")

st.sidebar.header("Pengaturan model")
model_name = st.sidebar.selectbox(
    "Pilih model",
    options=list(MODEL_FILES),
)
model = load_model(model_name)

st.sidebar.info(
    "Aplikasi menerima 20 fitur numerik yang sudah diekstraksi. "
    "Aplikasi tidak menerima URL mentah."
)

manual_tab, csv_tab = st.tabs(["Prediksi manual", "Upload CSV"])
with manual_tab:
    manual_prediction(model)
with csv_tab:
    csv_prediction(model)
