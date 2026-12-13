import unittest

import numpy as np
from sklearn.preprocessing import StandardScaler

from src.evaluate import evaluate


class DummyModel:
    def __init__(self, pred):
        self.pred = np.array(pred)

    def predict(self, X):
        return self.pred

    def predict_proba(self, X):
        return np.c_[1 - self.pred, self.pred]


class EvaluateTest(unittest.TestCase):
    def test_confusion_matrix_and_phishing_metrics(self):
        y = np.array([0, 0, 0, 0, 1, 1])
        result = evaluate(DummyModel([0, 0, 0, 1, 1, 0]), None, y)
        self.assertEqual((result["TP"], result["FN"], result["FP"], result["TN"]), (3, 1, 1, 1))
        self.assertAlmostEqual(result["recall_phishing"], 0.75)
        self.assertAlmostEqual(result["precision_phishing"], 0.75)

    def test_scaler_mean_is_from_training_data(self):
        X_train = np.array([[1.0], [2.0], [3.0]])
        X_test = np.array([[100.0], [200.0]])
        scaler = StandardScaler().fit(X_train)
        self.assertAlmostEqual(scaler.mean_[0], X_train.mean())
        self.assertGreater(abs(scaler.mean_[0] - X_test.mean()), 0)


if __name__ == "__main__":
    unittest.main()
