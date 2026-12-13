from pathlib import Path

import pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import f1_score, make_scorer, precision_score, recall_score


RANDOM_STATE = 42
TARGET = "label"
RAW_PATH = Path("data/raw/PhiUSIIL_Phishing_URL_Dataset.csv")
CLEAN_PATH = Path("data/processed/clean.csv")
TRAIN_PATH = Path("data/processed/train.csv")
TEST_PATH = Path("data/processed/test.csv")

CV = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
SCORING = {
    "recall_phishing": make_scorer(recall_score, pos_label=0),
    "precision_phishing": make_scorer(precision_score, pos_label=0),
    "f1_phishing": make_scorer(f1_score, pos_label=0),
}


def load_raw() -> pd.DataFrame:
    if not RAW_PATH.exists():
        raise FileNotFoundError(f"Dataset tidak ditemukan: {RAW_PATH}")
    return pd.read_csv(RAW_PATH)


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    required = {TARGET, "URL", "FILENAME"}
    missing_columns = required - set(df.columns)
    if missing_columns:
        raise ValueError(
            "Kolom wajib tidak ditemukan: " + ", ".join(sorted(missing_columns))
        )

    cleaned = df.drop_duplicates(subset="URL", keep="first").copy()
    cleaned = cleaned.drop(columns="FILENAME")
    if cleaned.isna().sum().sum():
        raise ValueError("Dataset masih memiliki nilai kosong setelah cleaning")
    if not cleaned[TARGET].isin([0, 1]).all():
        raise ValueError("Kolom label hanya boleh berisi 0 atau 1")
    return cleaned


def create_split(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    from sklearn.model_selection import train_test_split

    cleaned = clean_dataset(df)
    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(CLEAN_PATH, index=True)

    y = cleaned[TARGET]
    X = cleaned.drop(columns=TARGET)
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        stratify=y,
        random_state=RANDOM_STATE,
    )

    X_train.assign(label=y_train).to_csv(TRAIN_PATH, index=True)
    X_test.assign(label=y_test).to_csv(TEST_PATH, index=True)
    return pd.read_csv(TRAIN_PATH, index_col=0), pd.read_csv(TEST_PATH, index_col=0)


def load_clean() -> pd.DataFrame:
    if not CLEAN_PATH.exists():
        raise FileNotFoundError("Jalankan create_split() terlebih dahulu")
    return pd.read_csv(CLEAN_PATH, index_col=0)


def load_split() -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    if not TRAIN_PATH.exists() or not TEST_PATH.exists():
        raise FileNotFoundError("Jalankan create_split() terlebih dahulu")

    train = pd.read_csv(TRAIN_PATH, index_col=0)
    test = pd.read_csv(TEST_PATH, index_col=0)
    y_train, y_test = train[TARGET], test[TARGET]
    X_train = train.drop(columns=TARGET).select_dtypes(include="number")
    X_test = test[X_train.columns]
    return X_train, X_test, y_train, y_test
