import streamlit as st

from utils import FIGURES, TABLES, load_csv


st.set_page_config(
    page_title="Analisis Data",
    page_icon="📈",
    layout="wide",
)
st.title("Analisis Data")

st.subheader("Distribusi kelas")
st.image(FIGURES / "distribusi_kelas.png")

st.subheader("Korelasi fitur")
st.image(FIGURES / "korelasi.png")

st.subheader("Visualisasi EDA")
eda_files = sorted(FIGURES.glob("eda_*.png"))
selected_figure = st.selectbox(
    "Pilih fitur",
    [path.stem.removeprefix("eda_") for path in eda_files],
)
selected_path = FIGURES / f"eda_{selected_figure}.png"
st.image(selected_path, caption=selected_figure)

st.subheader("Statistik deskriptif")
statistics = load_csv(TABLES / "statistik_deskriptif.csv")
st.dataframe(statistics, width="stretch")
