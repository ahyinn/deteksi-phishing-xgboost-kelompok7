from pathlib import Path
from textwrap import dedent

import nbformat as nbf


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = ROOT / "notebooks"


def code(source: str):
    return nbf.v4.new_code_cell(dedent(source).strip())


def markdown(source: str):
    return nbf.v4.new_markdown_cell(dedent(source).strip())


def write_notebook(name: str, title: str, owner: str, cells):
    notebook = nbf.v4.new_notebook()
    notebook["metadata"] = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        },
        "language_info": {"name": "python"},
    }
    notebook.cells = [
        markdown(
            f"""
            # {title}
            **Pemilik:** {owner}

            Notebook ini dibuat untuk memenuhi kartu tugas proyek dan dijalankan dari akar repositori.
            """
        ),
        code(
            """
            import os
            import sys

            if os.path.basename(os.getcwd()) == "notebooks":
                os.chdir("..")
            sys.path.insert(0, os.getcwd())

            for folder in ["docs", "reports/figures", "reports/tables", "models", "data/processed"]:
                os.makedirs(folder, exist_ok=True)
            print("Folder kerja:", os.getcwd())
            """
        ),
        *cells,
    ]
    nbf.write(notebook, NOTEBOOKS / name)


def main():
    NOTEBOOKS.mkdir(parents=True, exist_ok=True)

    write_notebook(
        "01_cek_awal_lukmanul.ipynb",
        "T1-B – Muat Dataset dan Cek Awal",
        "Lukmanul Hakim",
        [
            code(
                """
                from src.common import load_raw

                df = load_raw()
                print("Ukuran dataset:", df.shape)
                print("Tipe kolom:", df.dtypes.value_counts().to_dict())
                print("Distribusi label:", df["label"].value_counts().to_dict())
                print("Nilai kosong:", int(df.isna().sum().sum()))
                print("Baris duplikat:", int(df.drop(columns="FILENAME").duplicated().sum()))
                print("URL duplikat:", int(df["URL"].duplicated().sum()))
                """
            ),
        ],
    )

    write_notebook(
        "01_kolom_teks_aldi.ipynb",
        "T1-C – Kolom Teks dan TLD",
        "Aldi Saputra",
        [
            code(
                """
                import pandas as pd
                from src.common import load_raw

                df = load_raw()
                teks = ["URL", "Domain", "TLD", "Title"]
                print(df[teks].head(10).to_string())
                print("Nilai unik:", df[teks].nunique().to_dict())
                print("20 TLD teratas:", df["TLD"].value_counts().head(20).to_dict())
                kosong = df["Title"].isna() | (df["Title"].astype(str).str.strip() == "")
                print("Title kosong:", int(kosong.sum()))
                print(pd.crosstab(df["TLD"], df["label"]).sort_values(1, ascending=False).head(10))
                """
            ),
        ],
    )

    write_notebook(
        "02a_eda_umum_lukmanul.ipynb",
        "T2-A – EDA Umum",
        "Lukmanul Hakim",
        [
            code(
                """
                import matplotlib.pyplot as plt
                import seaborn as sns
                from src.common import load_raw

                df = load_raw()
                num = clean.select_dtypes(include="number")
                print("Distribusi label:", df["label"].value_counts().to_dict())
                print("Nilai kosong:", int(df.isna().sum().sum()))
                print("Duplikat URL:", int(df["URL"].duplicated().sum()))
                num.describe().T.to_csv("reports/tables/statistik_deskriptif.csv")

                ax = sns.countplot(x="label", data=df)
                ax.set_xticks([0, 1], ["Phishing (0)", "Legitimate (1)"])
                ax.set_title("Distribusi kelas")
                plt.savefig("reports/figures/distribusi_kelas.png", dpi=200, bbox_inches="tight")
                plt.close()

                sns.heatmap(num.corr(), cmap="coolwarm", center=0)
                plt.title("Korelasi fitur numerik")
                plt.savefig("reports/figures/korelasi.png", dpi=200, bbox_inches="tight")
                plt.close()
                """
            ),
            markdown(
                """
                ## Interpretasi
                Data memiliki dua kelas yang tidak seimbang secara ekstrem. Nilai kosong tidak ditemukan.
                Duplikat URL perlu ditangani sebelum split untuk mencegah baris yang sama muncul di kedua bagian.
                """
            ),
        ],
    )

    write_notebook(
        "02b_korelasi_split_aldi.ipynb",
        "T2-B – Korelasi, Pencilan, dan Split",
        "Aldi Saputra",
        [
            code(
                """
                import pandas as pd
                from src.common import clean_dataset, create_split, load_raw

                df = load_raw()
                clean = clean_dataset(df)
                print("Ukuran sebelum cleaning:", df.shape)
                print("Ukuran sesudah cleaning:", clean.shape)
                print("Nilai kosong:", int(clean.isna().sum().sum()))
                print("URL duplikat:", int(clean["URL"].duplicated().sum()))

                num = df.drop(columns="FILENAME").select_dtypes(include="number")
                corr = num.corr()
                print("Korelasi terhadap label:")
                print(corr["label"].drop("label").abs().sort_values(ascending=False).head(15))

                fitur = num.drop(columns="label")
                q1, q3 = fitur.quantile(0.25), fitur.quantile(0.75)
                iqr = q3 - q1
                outliers = ((fitur < q1 - 1.5 * iqr) | (fitur > q3 + 1.5 * iqr)).sum()
                print("Pencilan IQR terbanyak:")
                print(outliers.sort_values(ascending=False).head(15))

                train, test = create_split(df)
                print("Ukuran train/test:", train.shape, test.shape)
                print("Index overlap:", train.index.intersection(test.index).size)
                print("URL overlap:", len(set(train["URL"]) & set(test["URL"])))
                print("Proporsi train:", train["label"].value_counts(normalize=True).to_dict())
                print("Proporsi test:", test["label"].value_counts(normalize=True).to_dict())
                """
            ),
        ],
    )

    write_notebook(
        "02c_eda_url_fadhila.ipynb",
        "T2-C – EDA Struktur URL",
        "Muhammad Fadhila Arifin",
        [
            code(
                """
                import matplotlib.pyplot as plt
                import seaborn as sns
                from src.common import load_raw

                df = load_raw()
                hitung = [
                    "URLLength", "DomainLength", "TLDLength", "NoOfSubDomain",
                    "NoOfObfuscatedChar", "NoOfLettersInURL", "NoOfDegitsInURL",
                    "NoOfEqualsInURL", "NoOfQMarkInURL", "NoOfAmpersandInURL",
                    "NoOfOtherSpecialCharsInURL",
                ]
                biner = [
                    "IsDomainIP", "HasObfuscation", "IsHTTPS",
                ]
                available = [c for c in hitung + biner if c in df.columns]
                print("Tidak ditemukan:", [c for c in hitung + biner if c not in df.columns])

                for column in [c for c in hitung if c in df.columns]:
                    print(df.groupby("label")[column].describe().round(3))
                    sns.boxplot(data=df, x="label", y=column)
                    plt.title(column)
                    plt.savefig(f"reports/figures/eda_{column}.png", dpi=200, bbox_inches="tight")
                    plt.close()

                for column in [c for c in biner if c in df.columns]:
                    print(df.groupby("label")[column].value_counts(normalize=True).unstack())
                """
            ),
        ],
    )

    write_notebook(
        "02d_eda_halaman_reksa.ipynb",
        "T2-D – EDA Isi dan Perilaku Halaman",
        "Reksa Chiara Ramadhan",
        [
            code(
                """
                import matplotlib.pyplot as plt
                import seaborn as sns
                from src.common import load_raw

                df = load_raw()
                hitung = [
                    "LineOfCode", "LargestLineLength", "NoOfPopup", "NoOfiFrame",
                    "NoOfImage", "NoOfCSS", "NoOfJS", "NoOfSelfRef",
                    "NoOfEmptyRef", "NoOfExternalRef",
                ]
                biner = [
                    "HasTitle", "HasFavicon", "Robots", "IsResponsive",
                    "NoOfURLRedirect", "NoOfSelfRedirect", "HasDescription",
                    "HasExternalFormSubmit", "HasSocialNet", "HasSubmitButton",
                    "HasHiddenFields", "HasPasswordField", "Bank", "Pay", "Crypto",
                    "HasCopyrightInfo",
                ]
                print("Tidak ditemukan:", [c for c in hitung + biner if c not in df.columns])

                for column in [c for c in hitung if c in df.columns]:
                    print(df.groupby("label")[column].describe().round(3))
                    sns.boxplot(data=df, x="label", y=column)
                    plt.title(column)
                    plt.savefig(f"reports/figures/eda_{column}.png", dpi=200, bbox_inches="tight")
                    plt.close()

                for column in [c for c in biner if c in df.columns]:
                    print(column, df[column].unique().tolist())
                    print(df.groupby("label")[column].value_counts(normalize=True).unstack())
                """
            ),
        ],
    )

    write_notebook(
        "02e_eda_turunan_dzaky.ipynb",
        "T2-E – EDA Fitur Turunan",
        "Dzaky Ribal Faiz",
        [
            code(
                """
                import matplotlib.pyplot as plt
                import seaborn as sns
                from src.common import load_raw

                df = load_raw()
                derived = [
                    "URLSimilarityIndex", "CharContinuationRate", "TLDLegitimateProb",
                    "URLCharProb", "DomainTitleMatchScore", "URLTitleMatchScore",
                ]
                print(df[derived].describe().T)
                print("Korelasi terhadap label:")
                print(df[derived + ["label"]].corr()["label"].drop("label").sort_values(ascending=False))

                for column in derived:
                    sns.boxplot(data=df, x="label", y=column)
                    plt.title(column)
                    plt.savefig(f"reports/figures/eda_{column}.png", dpi=200, bbox_inches="tight")
                    plt.close()
                """
            ),
        ],
    )

    write_notebook(
        "03a_logreg_fadhila.ipynb",
        "T3-A – Logistic Regression",
        "Muhammad Fadhila Arifin",
        [
            code(
                """
                from src.pipeline import train_logreg
                from src.common import load_split
                from src.evaluate import evaluate

                model, tuning = train_logreg()
                X_train, X_test, y_train, y_test = load_split()
                print("Parameter terbaik:", model.get_params()["clf"])
                print("Latih:", evaluate(model, X_train, y_train))
                print("Uji:", evaluate(model, X_test, y_test))
                print(tuning[[
                    "param_clf__C", "mean_test_recall_phishing",
                    "mean_test_precision_phishing", "mean_test_f1_phishing",
                ]].to_string(index=False))
                """
            ),
        ],
    )

    write_notebook(
        "03b_xgboost_reksa.ipynb",
        "T3-B – XGBoost dan Tuning",
        "Reksa Chiara Ramadhan",
        [
            code(
                """
                from src.pipeline import train_xgb
                from src.common import load_split
                from src.evaluate import evaluate

                model, tuning = train_xgb()
                X_train, X_test, y_train, y_test = load_split()
                print("Parameter terbaik:", model.get_params())
                print("Latih:", evaluate(model, X_train, y_train))
                print("Uji:", evaluate(model, X_test, y_test))
                print(tuning.sort_values("rank_test_recall_phishing")[[
                    "params", "mean_test_recall_phishing",
                    "mean_test_precision_phishing", "mean_test_f1_phishing",
                    "mean_train_recall_phishing",
                ]].head(10).to_string(index=False))
                """
            ),
        ],
    )

    write_notebook(
        "03c_seleksi_fitur_lukmanul.ipynb",
        "T3-C – Seleksi Fitur",
        "Lukmanul Hakim",
        [
            code(
                """
                import joblib
                import pandas as pd
                from src.pipeline import select_features
                from src.common import load_split
                from src.evaluate import evaluate

                top, candidates = select_features(k_final=20)
                X_train, X_test, y_train, y_test = load_split()
                best = joblib.load("models/xgb_best.joblib")
                importance = pd.Series(
                    best.feature_importances_,
                    index=X_train.columns,
                ).sort_values(ascending=False)
                print("10 fitur teratas:")
                print(importance.head(10))
                print("CV kandidat:", candidates.to_string(index=False))
                selected = joblib.load("models/xgb_selected.joblib")
                print("Skenario C:", evaluate(selected, X_test[top], y_test))
                """
            ),
        ],
    )

    write_notebook(
        "03d_skenario_d_aldi.ipynb",
        "T3-D – Skenario D",
        "Aldi Saputra",
        [
            code(
                """
                import pandas as pd
                from src.pipeline import train_logreg_selected
                from src.common import load_split
                from src.evaluate import evaluate

                model = train_logreg_selected()
                top = pd.read_csv("reports/tables/fitur_terpilih.csv", header=None)[0].tolist()
                X_train, X_test, y_train, y_test = load_split()
                print("Skenario D:", evaluate(model, X_test[top], y_test))
                """
            ),
        ],
    )

    write_notebook(
        "03e_evaluasi_dzaky.ipynb",
        "T3-E – Evaluasi Semua Skenario",
        "Dzaky Ribal Faiz",
        [
            code(
                """
                from src.pipeline import evaluate_scenarios

                comparison = evaluate_scenarios()
                print(comparison.round(4).to_string())
                """
            ),
        ],
    )

    write_notebook(
        "05_demo_dzaky.ipynb",
        "T5-A – Demo Model",
        "Dzaky Ribal Faiz",
        [
            code(
                """
                from src.pipeline import demo_samples

                demo = demo_samples(n=5)
                labels = {0: "Phishing", 1: "Legitimate"}
                for row in demo.to_dict("records"):
                    print(row["URL"])
                    print(
                        " aktual:", labels[row["actual"]],
                        "| prediksi:", labels[row["prediction"]],
                        "| P(Phishing):", round(row["probability_phishing"], 4),
                    )
                """
            ),
        ],
    )


if __name__ == "__main__":
    main()
