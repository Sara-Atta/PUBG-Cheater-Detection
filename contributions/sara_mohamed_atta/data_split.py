"""Group-aware train and test split for the player-level dataset."""

from sklearn.model_selection import StratifiedGroupKFold


def split_players(table):
    # All players of one account stay in the same set, so the test has only new people.
    x = table.drop(columns=["is_cheater", "account"])
    y = table["is_cheater"]
    folds = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)
    train, test = next(folds.split(x, y, table["account"]))
    return x.iloc[train], x.iloc[test], y.iloc[train], y.iloc[test], table["account"].iloc[train]
