from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)


def evaluate(model, X, y) -> dict:
    pred = model.predict(X)
    proba = model.predict_proba(X)[:, 1]
    cm = confusion_matrix(y, pred, labels=[0, 1])
    return {
        "accuracy": accuracy_score(y, pred),
        "precision_phishing": precision_score(y, pred, pos_label=0),
        "recall_phishing": recall_score(y, pred, pos_label=0),
        "f1_phishing": f1_score(y, pred, pos_label=0),
        "roc_auc": roc_auc_score(y, proba),
        "TP": int(cm[0, 0]),
        "FN": int(cm[0, 1]),
        "FP": int(cm[1, 0]),
        "TN": int(cm[1, 1]),
    }
