from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


def with_scaling(model):
    return Pipeline([("scaler", StandardScaler()), ("model", model)])


def without_scaling(model):
    return Pipeline([("model", model)])


def basic_models():
    # "balanced" and equal priors make the small class (cheaters) as important as the big one.
    return {
        "Logistic Regression": (
            with_scaling(LogisticRegression(class_weight="balanced", max_iter=2000)),
            {"model__C": [1, 10, 100, 1000]},
        ),
        "Naive Bayes": (
            without_scaling(GaussianNB(priors=[0.5, 0.5])),
            {"model__var_smoothing": [1e-9, 1e-8, 1e-7, 1e-6]},
        ),
        "Decision Tree": (
            without_scaling(DecisionTreeClassifier(class_weight="balanced", random_state=42)),
            {"model__max_depth": [5, 10, 15], "model__min_samples_leaf": [20, 50, 100]},
        ),
    }
