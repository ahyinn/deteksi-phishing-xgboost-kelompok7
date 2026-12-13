import streamlit as st

from utils import FIGURES, TABLES, load_csv


st.set_page_config(
    page_title="Perbandingan Model",
    page_icon="📊",
    layout="wide",
)
st.title("Perbandingan Model")

comparison = load_csv(TABLES / "perbandingan_model.csv")
st.dataframe(comparison, width="stretch")

metric = st.selectbox(
    "Pilih metrik",
    ["accuracy", "precision_phishing", "recall_phishing", "f1_phishing", "roc_auc"],
)
chart = comparison.set_index("skenario")[[metric]]
st.bar_chart(chart)

scenario = st.selectbox(
    "Pilih confusion matrix",
    comparison["skenario"].tolist(),
)
matrix_files = {
    "A_LogReg_semua": "cm_A_LogReg_semua.png",
    "B_XGB_semua": "cm_B_XGB_semua.png",
    "C_XGB_terpilih": "cm_C_XGB_terpilih.png",
    "D_LogReg_terpilih": "cm_D_LogReg_terpilih.png",
}
st.image(FIGURES / matrix_files[scenario], caption=scenario)
