from pathlib import Path

import matplotlib
from sklearn.metrics import ConfusionMatrixDisplay, PrecisionRecallDisplay

matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPORTS = Path(__file__).resolve().parents[2] / "reports"

def draw_charts(table, y_test, scores, winner, threshold):
    colors = ["#27877D", "#C85D4E"]

    # Chart 1: class balance
    counts = table["is_cheater"].value_counts().sort_index()
    bars = plt.bar(["Human", "Cheater"], counts, color=colors)
    plt.bar_label(bars)
    plt.title("Number of players in each class")
    save_chart("class_balance.png")

    # Chart 2: missing values
    missing = table.isna().sum()
    missing = missing[missing > 0].sort_values()
    bars = plt.barh(missing.index, missing, color=colors[0])
    plt.bar_label(bars)
    plt.xlim(0, missing.max() * 1.15)
    plt.title("Missing values before cleaning")
    save_chart("missing_values.png")

    # Chart 3: outliers
    plt.boxplot([table["login_count"].dropna(), table["links_126"]],
                tick_labels=["login_count", "links_126"])
    plt.yscale("symlog")
    plt.title("Outliers before clipping (log scale)")
    save_chart("outliers.png")

    # Chart 4: precision and recall of the five models
    axis = plt.gca()
    for name, score in scores.items():
        PrecisionRecallDisplay.from_predictions(y_test, score, name=name, ax=axis)
    plt.title("Precision and recall on the test players")
    plt.legend(loc="lower left", fontsize=8)
    save_chart("precision_recall.png")

    # Chart 5: confusion matrix of the winner
    ConfusionMatrixDisplay.from_predictions(
        y_test, scores[winner] >= threshold, display_labels=["Human", "Cheater"],
        cmap="Blues", colorbar=False,
    )
    plt.title(f"{winner}, threshold {threshold}")
    save_chart("confusion_matrix.png")


def save_chart(file_name):
    REPORTS.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(REPORTS / file_name, dpi=130)
    plt.close()
