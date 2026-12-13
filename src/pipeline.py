from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.base import clone
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from xgboost import XGBClassifier

from src.common import CV, RANDOM_STATE, SCORING, TEST_PATH, load_split
from src.evaluate import evaluate


MODELS = Path("models")
TABLES = Path("reports/tables")
FIGURES = Path("reports/figures")


def train_logreg() -> tuple[Pipeline, pd.DataFrame]:
    X_train, X_test, y_train, y_test = load_split()
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("clf", LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)),
    ])
    search = GridSearchCV(
        pipe,
        {"clf__C": [0.01, 0.1, 1, 10]},
        scoring=SCORING,
        refit="recall_phishing",
        cv=CV,
        n_jobs=-1,
        return_train_score=True,
    )
    search.fit(X_train, y_train)
    tuning = pd.DataFrame(search.cv_results_)
    TABLES.mkdir(parents=True, exist_ok=True)
    tuning.to_csv(TABLES / "tuning_logreg.csv", index=False)
    MODELS.mkdir(parents=True, exist_ok=True)
    joblib.dump(search.best_estimator_, MODELS / "logreg_best.joblib")
    return search.best_estimator_, tuning


def train_xgb() -> tuple[XGBClassifier, pd.DataFrame]:
    X_train, X_test, y_train, y_test = load_split()
    model = XGBClassifier(
        eval_metric="logloss",
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )
    param_distributions = {
        "n_estimators": [100, 200, 300],
        "max_depth": [3, 5, 7],
        "learning_rate": [0.05, 0.1, 0.2],
        "subsample": [0.8, 1.0],
    }
    search = RandomizedSearchCV(
        model,
        param_distributions,
        n_iter=20,
        scoring=SCORING,
        refit="recall_phishing",
        cv=CV,
        n_jobs=1,
        random_state=RANDOM_STATE,
        return_train_score=True,
    )
    search.fit(X_train, y_train)
    tuning = pd.DataFrame(search.cv_results_)
    TABLES.mkdir(parents=True, exist_ok=True)
    tuning.to_csv(TABLES / "tuning_xgb.csv", index=False)
    MODELS.mkdir(parents=True, exist_ok=True)
    joblib.dump(search.best_estimator_, MODELS / "xgb_best.joblib")
    return search.best_estimator_, tuning


def select_features(k_final: int = 20) -> tuple[list[str], pd.DataFrame]:
    X_train, X_test, y_train, y_test = load_split()
    best_xgb = joblib.load(MODELS / "xgb_best.joblib")
    importance = pd.Series(
        best_xgb.feature_importances_,
        index=X_train.columns,
    ).sort_values(ascending=False)
    rows = []
    for k in [10, 20, 30]:
        top = importance.head(k).index.tolist()
        cv = cross_validate(
            clone(best_xgb),
            X_train[top],
            y_train,
            cv=CV,
            scoring=SCORING,
        )
        rows.append({
            "k": k,
            "recall_phishing": cv["test_recall_phishing"].mean(),
            "precision_phishing": cv["test_precision_phishing"].mean(),
            "f1_phishing": cv["test_f1_phishing"].mean(),
        })
    candidates = pd.DataFrame(rows)
    candidates.to_csv(TABLES / "seleksi_fitur_cv.csv", index=False)
    top = importance.head(k_final).index.tolist()
    pd.Series(top).to_csv(TABLES / "fitur_terpilih.csv", index=False, header=False)
    selected = clone(best_xgb).fit(X_train[top], y_train)
    joblib.dump(selected, MODELS / "xgb_selected.joblib")
    return top, candidates


def train_logreg_selected() -> Pipeline:
    X_train, X_test, y_train, y_test = load_split()
    top = pd.read_csv(TABLES / "fitur_terpilih.csv", header=None)[0].tolist()
    lr = joblib.load(MODELS / "logreg_best.joblib")
    selected = clone(lr).fit(X_train[top], y_train)
    joblib.dump(selected, MODELS / "logreg_selected.joblib")
    return selected


def evaluate_scenarios() -> pd.DataFrame:
    X_train, X_test, y_train, y_test = load_split()
    top = pd.read_csv(TABLES / "fitur_terpilih.csv", header=None)[0].tolist()
    scenarios = [
        ("A_LogReg_semua", "logreg_best.joblib", list(X_train.columns)),
        ("B_XGB_semua", "xgb_best.joblib", list(X_train.columns)),
        ("C_XGB_terpilih", "xgb_selected.joblib", top),
        ("D_LogReg_terpilih", "logreg_selected.joblib", top),
    ]
    rows = []
    FIGURES.mkdir(parents=True, exist_ok=True)
    for name, filename, columns in scenarios:
        model = joblib.load(MODELS / filename)
        result = evaluate(model, X_test[columns], y_test)
        result["skenario"] = name
        rows.append(result)
        ConfusionMatrixDisplay.from_estimator(
            model,
            X_test[columns],
            y_test,
            labels=[0, 1],
            display_labels=["Phishing (0)", "Legitimate (1)"],
        )
        plt.title(name)
        plt.savefig(FIGURES / f"cm_{name}.png", dpi=200, bbox_inches="tight")
        plt.close()
    comparison = pd.DataFrame(rows).set_index("skenario")
    comparison.to_csv(TABLES / "perbandingan_model.csv")
    return comparison


def error_analysis() -> tuple[pd.DataFrame, pd.DataFrame]:
    X_train, X_test, y_train, y_test = load_split()
    model = joblib.load(MODELS / "xgb_best.joblib")
    pred = pd.Series(model.predict(X_test), index=X_test.index)
    fn = X_test.index[(y_test == 0) & (pred == 1)]
    fp = X_test.index[(y_test == 1) & (pred == 0)]
    urls = pd.read_csv(TEST_PATH, index_col=0)["URL"]
    fn_rows = X_test.loc[fn].assign(
        URL=urls.loc[fn],
        actual="Phishing",
        prediction="Legitimate",
    )
    fp_rows = X_test.loc[fp].assign(
        URL=urls.loc[fp],
        actual="Legitimate",
        prediction="Phishing",
    )
    fn_rows.to_csv(TABLES / "false_negative.csv")
    fp_rows.to_csv(TABLES / "false_positive.csv")
    return fn_rows, fp_rows


def demo_samples(n: int = 5) -> pd.DataFrame:
    X_train, X_test, y_train, y_test = load_split()
    model = joblib.load(MODELS / "xgb_best.joblib")
    sample = X_test.sample(n, random_state=7)
    urls = pd.read_csv(TEST_PATH, index_col=0)["URL"]
    rows = []
    for index, features in sample.iterrows():
        pred = int(model.predict(features.to_frame().T)[0])
        proba = model.predict_proba(features.to_frame().T)[0]
        rows.append({
            "index": index,
            "URL": urls.loc[index],
            "actual": int(y_test.loc[index]),
            "prediction": pred,
            "probability_phishing": float(proba[0]),
            "probability_legitimate": float(proba[1]),
        })
    demo = pd.DataFrame(rows)
    demo.to_csv(TABLES / "demo_samples.csv", index=False)
    return demo
