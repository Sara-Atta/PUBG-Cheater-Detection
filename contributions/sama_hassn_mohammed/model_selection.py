from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import GridSearchCV, StratifiedGroupKFold
from sklearn.svm import LinearSVC

from contributions.sara_mahmoud_mohamed.baseline_models import (
    with_scaling,
    without_scaling,
)


def advanced_models():
    return {
        "SVM": (
            with_scaling(LinearSVC(class_weight="balanced", random_state=42)),
            {"model__C": [0.01, 0.1, 1, 10]},
        ),
        "Gradient Boosting (bonus)": (
            without_scaling(HistGradientBoostingClassifier(class_weight="balanced", random_state=42)),
            {"model__max_leaf_nodes": [31, 63, 127], "model__learning_rate": [0.05, 0.1, 0.2]},
        ),
    }


def tune_models(models, x_train, y_train, accounts):
    folds = StratifiedGroupKFold(n_splits=3, shuffle=True, random_state=42)
    searches = {}
    for name, (model, settings) in models.items():
        print("Training", name)
        search = GridSearchCV(model, settings, scoring="average_precision", cv=folds, n_jobs=3)
        search.fit(x_train, y_train, groups=accounts)
        searches[name] = search
    return searches


def choose_winner(searches):
    # The best model has the highest cross-validation score. The test set is not used here.
    return max(searches, key=lambda name: searches[name].best_score_)
