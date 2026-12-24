"""Extra Trees model and search grid from Sara Mohamed Atta."""

from sklearn.ensemble import ExtraTreesClassifier

from contributions.sara_mahmoud_mohamed.baseline_models import without_scaling


def extra_trees_model():
    """Second bonus model, presented by Sara Mohamed Atta."""
    return {
        "Extra Trees (bonus)": (
            without_scaling(ExtraTreesClassifier(
                n_estimators=150, class_weight="balanced", random_state=42, n_jobs=1,
            )),
            {"model__max_features": ["sqrt", 0.5], "model__min_samples_leaf": [1, 5]},
        ),
    }
