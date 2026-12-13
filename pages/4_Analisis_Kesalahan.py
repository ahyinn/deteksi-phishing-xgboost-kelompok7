import streamlit as st

from utils import TABLES, load_csv


st.set_page_config(
    page_title="Analisis Kesalahan",
    page_icon="⚠️",
    layout="wide",
)
st.title("Analisis Kesalahan")

false_negative = load_csv(TABLES / "false_negative.csv")
false_positive = load_csv(TABLES / "false_positive.csv")

col1, col2 = st.columns(2)
col1.metric("False Negative", len(false_negative))
col2.metric("False Positive", len(false_positive))

fn_tab, fp_tab = st.tabs(["False Negative", "False Positive"])
with fn_tab:
    st.write(
        "Phishing yang salah diprediksi sebagai legitimate. "
        "Kasus ini menjadi perhatian utama karena risikonya lebih besar."
    )
    if false_negative.empty:
        st.info("Tidak ada false negative pada hasil yang tersedia.")
    else:
        st.dataframe(false_negative, width="stretch")

with fp_tab:
    st.write(
        "Legitimate yang salah diprediksi sebagai phishing."
    )
    if false_positive.empty:
        st.info("Tidak ada false positive pada hasil yang tersedia.")
    else:
        st.dataframe(false_positive, width="stretch")
