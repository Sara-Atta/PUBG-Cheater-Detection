"""Train the six models and export evaluation and demo artifacts."""

import json

import joblib
import pandas as pd
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score

from clean_data import DATA, FOLDER, TEXT_COLUMNS, learn_rules, prepare
from contributions.rodina_haitham_mohamed.charts import REPORTS, draw_charts, save_chart
from contributions.sama_hassn_mohammed.model_selection import (
    advanced_models, choose_winner, tune_models,
)
from contributions.sara_mahmoud_mohamed.baseline_models import (
    basic_models, with_scaling, without_scaling,
)
from contributions.sara_mohamed_atta.data_split import split_players
from contributions.sara_mohamed_atta.extra_trees import extra_trees_model
from contributions.sara_mohamed_atta.evaluation import (
    calculate_scores, choose_threshold, get_score,
)

MODELS = FOLDER / "models"


def write_demo_data(table, predictions):
    """Export two synthetic profiles and aggregate held-out score histograms."""
    features = table.drop(columns=["account", "is_cheater"])
    examples, histograms = [], []
    for label, name in enumerate(("Human-like example", "Bot-like example")):
        group = features.loc[table["is_cheater"] == label]
        profile = group.drop(columns=TEXT_COLUMNS).median().to_dict()
        for column in TEXT_COLUMNS:
            profile[column] = str(group[column].mode().iloc[0])
        examples.append({"name": name, "features": profile})

        scores = predictions.loc[predictions["is_cheater"] == label, "score"]
        bins = (scores * 100).astype(int).clip(upper=99)
        histograms.append(bins.value_counts().reindex(range(100), fill_value=0).tolist())

    bundle = {"examples": examples, "histograms": histograms}
    (REPORTS / "demo_data.json").write_text(json.dumps(bundle, indent=2, allow_nan=False) + "\n")


def main():
    table = pd.read_csv(DATA / "player_table.csv", index_col="player")
    x_train, x_test, y_train, y_test, accounts = split_players(table)
    rules = learn_rules(x_train)
    x_train, x_test = prepare(x_train, rules), prepare(x_test, rules)

    models = {**basic_models(), **advanced_models(), **extra_trees_model()}
    searches = tune_models(models, x_train, y_train, accounts)
    winner = choose_winner(searches)
    best_model = searches[winner].best_estimator_

    rows, scores = [], {}
    for name, search in searches.items():
        scores[name] = get_score(search.best_estimator_, x_test)
        row = {"model": name, "cv_score": search.best_score_, "best_settings": search.best_params_}
        row.update(calculate_scores(y_test, search.predict(x_test), scores[name]))
        rows.append(row)
    comparison = pd.DataFrame(rows).sort_values("cv_score", ascending=False)
    REPORTS.mkdir(parents=True, exist_ok=True)
    MODELS.mkdir(parents=True, exist_ok=True)
    comparison.to_csv(REPORTS / "model_comparison.csv", index=False)
    print(comparison.drop(columns="best_settings").round(3).to_string(index=False))

    threshold = choose_threshold(best_model, x_train, y_train, accounts)
    results = {"winner": winner, "threshold": threshold, "train_players": len(x_train),
               "test_players": len(x_test), "test_cheaters": int(y_test.sum())}
    for name, limit in [("default", 0.5), ("tuned", threshold)]:
        predicted = scores[winner] >= limit
        results[name] = calculate_scores(y_test, predicted, scores[winner])
        results[name]["confusion_matrix"] = confusion_matrix(y_test, predicted).tolist()
    (REPORTS / "results.json").write_text(json.dumps(results, indent=2))
    print("Winner:", winner)
    print(json.dumps(results, indent=2))

    joblib.dump({"model": best_model, "rules": rules, "threshold": threshold},
                MODELS / "cheater_model.joblib", compress=3)
    predictions = pd.DataFrame({"is_cheater": y_test, "score": scores[winner]})
    predictions.to_csv(REPORTS / "test_predictions.csv")

    write_demo_data(table, predictions)
    draw_charts(table, y_test, scores, winner, threshold)


if __name__ == "__main__":
    main()
