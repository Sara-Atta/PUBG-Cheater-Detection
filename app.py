"""Serve the local Flask demo for the trained Aion bot classifier."""

import json

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request

from clean_data import FOLDER, prepare

app = Flask(__name__)
REPORTS = FOLDER / "reports"
saved = joblib.load(FOLDER / "models" / "cheater_model.joblib")
results = json.loads((REPORTS / "results.json").read_text())
demo = json.loads((REPORTS / "demo_data.json").read_text())
examples = pd.DataFrame([example["features"] for example in demo["examples"]])

FIELDS = {"total_actions": 10_000_000, "top_action_share": 1, "login_days": 88, "links_126": 10_000}
typical = examples[list(FIELDS)].copy()
typical["top_action_share"] *= 100


@app.route("/")
def home():
    page_data = {
        "players": examples[list(FIELDS)].to_dict("index"),
        "humans": demo["histograms"][0],
        "cheaters": demo["histograms"][1],
        "threshold": saved["threshold"],
    }
    return render_template(
        "index.html", page_data=page_data, names=[example["name"] for example in demo["examples"]],
        typical=typical, results=results,
    )


@app.route("/check", methods=["POST"])
def check():
    try:
        data = request.get_json()
        player = examples.loc[[int(data["player"])]].copy()
        for field, biggest in FIELDS.items():
            value = float(data[field])
            if not 0 <= value <= biggest:
                raise ValueError
            player[field] = value
    except (KeyError, TypeError, ValueError):
        return jsonify(error="Fill in every value with a number in the allowed range."), 400

    score = saved["model"].predict_proba(prepare(player, saved["rules"]))[0, 1]
    return jsonify(score=float(score))


if __name__ == "__main__":
    app.run(port=5000)
