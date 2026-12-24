import pandas as pd

from contributions.reem_hany_salouma.data_cleaning import (
    TEXT_COLUMNS,
    fill_missing,
    learn_fill_values,
)

OUTLIER_COLUMNS = [
    "links_126", "links_134", "links_219", "links_229", "links_acha",
    "login_count", "network_count", "total_actions", "action_types", "top_action_share",
]


def learn_limits(train, factor=1.5):
    limits = {}
    for column in OUTLIER_COLUMNS:
        q1 = train[column].quantile(0.25)
        q3 = train[column].quantile(0.75)
        iqr = q3 - q1
        limits[column] = (q1 - factor * iqr, q3 + factor * iqr)
    return limits


def learn_rules(train):
    rules = {
        "fill": learn_fill_values(train),
        "limits": learn_limits(train),
        "networks": train["main_network"].value_counts().index[:10].tolist(),
    }
    rules["columns"] = encode_text(fill_missing(train, rules), rules).columns.tolist()
    return rules


def clip_outliers(table, rules):
    table = table.copy()
    for column, (low, high) in rules["limits"].items():
        table[column] = table[column].clip(low, high)
    return table


def encode_text(table, rules):
    # Keep the 10 most common networks and call the rest "Other".
    table = table.copy()
    known = table["main_network"].isin(rules["networks"])
    table["main_network"] = table["main_network"].where(known, "Other")
    return pd.get_dummies(table, columns=TEXT_COLUMNS, dtype=int)


def prepare(table, rules):
    table = fill_missing(table, rules)
    table = clip_outliers(table, rules)
    table = encode_text(table, rules)
    # Use the same columns in the same order as the training data.
    return table.reindex(columns=rules["columns"], fill_value=0).astype(float)
