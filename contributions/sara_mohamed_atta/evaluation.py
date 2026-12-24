"""Classification metrics and a precision-based decision threshold."""

from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict

WANTED_PRECISION = 0.90


def get_score(model, x):
    # SVM gives a distance from the line. The other models give a probability.
    if hasattr(model, "predict_proba"):
        return model.predict_proba(x)[:, 1]
    return model.decision_function(x)


def calculate_scores(y, predicted, score):
    return {
        "accuracy": accuracy_score(y, predicted),
        "precision": precision_score(y, predicted),
        "recall": recall_score(y, predicted),
        "f1": f1_score(y, predicted),
        "roc_auc": roc_auc_score(y, score),
        "average_precision": average_precision_score(y, score),
    }


def choose_threshold(model, x_train, y_train, accounts):
    # Find the lowest threshold that reaches the wanted precision, using training data only.
    folds = StratifiedGroupKFold(n_splits=3, shuffle=True, random_state=42)
    score = cross_val_predict(
        model, x_train, y_train, groups=accounts, cv=folds, method="predict_proba"
    )[:, 1]
    precision, recall, thresholds = precision_recall_curve(y_train, score)
    good = precision[:-1] >= WANTED_PRECISION
    return round(float(thresholds[good][0]), 2)
