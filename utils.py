from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parent
MODEL_FILES = {
    "XGBoost": ROOT / "models" / "xgb_selected.joblib",
    "Logistic Regression": ROOT / "models" / "logreg_selected.joblib",
}
TABLES = ROOT / "reports" / "tables"
FIGURES = ROOT / "reports" / "figures"

FEATURES = [
    "URLSimilarityIndex",
    "LineOfCode",
    "IsHTTPS",
    "NoOfSelfRef",
    "NoOfExternalRef",
    "NoOfImage",
    "LargestLineLength",
    "HasDescription",
    "HasCopyrightInfo",
    "NoOfJS",
    "NoOfCSS",
    "IsDomainIP",
    "DomainLength",
    "TLDLegitimateProb",
    "URLCharProb",
    "TLDLength",
    "CharContinuationRate",
    "URLLength",
    "NoOfQMarkInURL",
    "NoOfEqualsInURL",
]

FEATURE_SETTINGS = {
    "URLSimilarityIndex": (0.155574, 100.0, 78.497537, 0.01),
    "LineOfCode": (2.0, 442666.0, 1143.790602, 1.0),
    "IsHTTPS": (0.0, 1.0, 1.0, 1.0),
    "NoOfSelfRef": (0.0, 27397.0, 65.187777, 1.0),
    "NoOfExternalRef": (0.0, 27516.0, 49.348936, 1.0),
    "NoOfImage": (0.0, 8956.0, 26.120232, 1.0),
    "LargestLineLength": (22.0, 13975730.0, 12644.28, 1.0),
    "HasDescription": (0.0, 1.0, 0.0, 1.0),
    "HasCopyrightInfo": (0.0, 1.0, 0.0, 1.0),
    "NoOfJS": (0.0, 6957.0, 10.538697, 1.0),
    "NoOfCSS": (0.0, 35820.0, 6.343251, 1.0),
    "IsDomainIP": (0.0, 1.0, 0.0, 1.0),
    "DomainLength": (4.0, 110.0, 21.456022, 1.0),
    "TLDLegitimateProb": (0.0, 0.522907, 0.260503, 0.000001),
    "URLCharProb": (0.001083, 0.090824, 0.055760, 0.000001),
    "TLDLength": (2.0, 13.0, 2.764269, 1.0),
    "CharContinuationRate": (0.0, 1.0, 0.8459, 0.01),
    "URLLength": (13.0, 6097.0, 34.545516, 1.0),
    "NoOfQMarkInURL": (0.0, 4.0, 0.029422, 1.0),
    "NoOfEqualsInURL": (0.0, 176.0, 0.062327, 1.0),
}

BINARY_FEATURES = {
    "IsHTTPS",
    "HasDescription",
    "HasCopyrightInfo",
    "IsDomainIP",
}


@st.cache_resource
def load_model(model_name: str):
    return joblib.load(MODEL_FILES[model_name])


@st.cache_data
def load_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def prediction_frame(model, feature_frame: pd.DataFrame) -> pd.DataFrame:
    predictions = model.predict(feature_frame)
    probabilities = model.predict_proba(feature_frame)
    classes = list(model.classes_)
    probability_columns = {
        int(label): probabilities[:, index]
        for index, label in enumerate(classes)
    }
    return pd.DataFrame({
        "Prediksi": [
            "Phishing" if int(value) == 0 else "Legitimate"
            for value in predictions
        ],
        "Probabilitas Phishing": probability_columns[0],
        "Probabilitas Legitimate": probability_columns[1],
    })


def show_prediction(model, feature_frame: pd.DataFrame):
    result = prediction_frame(model, feature_frame)
    row = result.iloc[0]
    if row["Prediksi"] == "Phishing":
        st.error("Prediksi: **PHISHING**")
    else:
        st.success("Prediksi: **LEGITIMATE**")

    st.metric(
        "Probabilitas phishing",
        f"{row['Probabilitas Phishing']:.2%}",
    )
    st.bar_chart(
        pd.DataFrame({
            "Probabilitas": [
                row["Probabilitas Phishing"],
                row["Probabilitas Legitimate"],
            ]
        }, index=["Phishing", "Legitimate"])
    )


def manual_prediction(model):
    st.subheader("Prediksi manual")
    st.caption("Masukkan 20 fitur numerik yang digunakan oleh model terpilih.")

    values = {}
    with st.form("manual_form"):
        columns = st.columns(2)
        for index, feature in enumerate(FEATURES):
            minimum, maximum, default, step = FEATURE_SETTINGS[feature]
            with columns[index % 2]:
                if feature in BINARY_FEATURES:
                    values[feature] = st.selectbox(
                        feature,
                        options=[0, 1],
                        index=int(default),
                        format_func=lambda value: "Ya (1)" if value == 1 else "Tidak (0)",
                    )
                else:
                    values[feature] = st.number_input(
                        feature,
                        min_value=float(minimum),
                        max_value=float(maximum),
                        value=float(default),
                        step=float(step),
                    )

        submitted = st.form_submit_button("Prediksi", type="primary")

    if submitted:
        feature_frame = pd.DataFrame([values], columns=FEATURES)
        show_prediction(model, feature_frame)


def csv_prediction(model):
    st.subheader("Prediksi dari CSV")
    uploaded_file = st.file_uploader(
        "Unggah CSV dengan 20 fitur",
        type=["csv"],
    )

    if uploaded_file is None:
        template = pd.DataFrame(
            [{feature: FEATURE_SETTINGS[feature][2] for feature in FEATURES}]
        )
        st.download_button(
            "Unduh template CSV",
            template.to_csv(index=False).encode("utf-8"),
            file_name="template_fitur_phishing.csv",
            mime="text/csv",
        )
        return

    source = pd.read_csv(uploaded_file)
    missing = [feature for feature in FEATURES if feature not in source.columns]
    if missing:
        st.error("Kolom wajib belum tersedia: " + ", ".join(missing))
        return

    feature_frame = source[FEATURES].apply(pd.to_numeric, errors="coerce")
    invalid = feature_frame.isna().any(axis=1)
    if invalid.any():
        st.error(
            f"Terdapat {int(invalid.sum())} baris dengan nilai kosong atau bukan angka."
        )
        return

    st.dataframe(source.head(), width="stretch")
    if st.button("Prediksi semua baris", type="primary"):
        result = prediction_frame(model, feature_frame)
        output = source.copy()
        output[result.columns] = result
        st.dataframe(output, width="stretch")
        st.download_button(
            "Unduh hasil prediksi",
            output.to_csv(index=False).encode("utf-8"),
            file_name="hasil_prediksi_phishing.csv",
            mime="text/csv",
        )
