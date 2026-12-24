"""Load the team or HCRL input files and build one row per player."""

from pathlib import Path

import pandas as pd

from contributions.reem_hany_salouma.data_cleaning import (
    TEXT_COLUMNS, fill_missing, fix_missing_accounts, learn_fill_values,
    remove_duplicates, remove_unknown_players,
)
from contributions.sara_mahmoud_mohamed.player_table import (
    build_table, summarize_actions, summarize_logins, summarize_parties,
)
from feature_preparation import (
    OUTLIER_COLUMNS, clip_outliers, encode_text, learn_limits, learn_rules, prepare,
)


FOLDER = Path(__file__).resolve().parent
DATA = FOLDER / "data"


def read_input(local_name, original_name, **kwargs):
    local_path = DATA / local_name
    source_path = DATA / "hcrl" / original_name
    if local_path.is_file():
        return pd.read_csv(local_path, **kwargs)
    if source_path.is_file():
        return pd.read_csv(source_path, **kwargs)
    raise FileNotFoundError(
        f"Missing {local_path.relative_to(FOLDER)} or {source_path.relative_to(FOLDER)}. "
        "See data/README.md for dataset setup."
    )


def load_files():
    players = read_input("players.csv", "(before) Social interaction diversity features.csv")
    logins = read_input(
        "login_log.csv.xz", "(before) Player information features.csv",
        usecols=["Act_time", "Actor", "A_Acc", "etc_str1", "etc_num2"],
    )
    parties = read_input(
        "party_log.csv", "(before) Group activities features.csv",
        usecols=["Act_time", "Log_ID", "Actor", "A_Acc"],
    )
    actions = read_input(
        "action_counts.csv.gz", "(before) Player actions features.csv",
        usecols=["Actor", "A_Acc", "Log_ID", "count"],
    )

    # Give the columns clear names.
    players = players.rename(columns={
        "Actor": "player", "A_Acc": "account", "GuildAct_count": "guild_actions",
        "GuildJoin_count": "joined_guild", "a126_5_Degree": "links_126",
        "a134_5_Degree": "links_134", "a219_5_Degree": "links_219",
        "a229_5_Degree": "links_229", "a247_5_Degree": "links_247",
        "acha_5_Degree": "links_acha", "Type": "type",
    })
    logins = logins.rename(columns={
        "Act_time": "time", "Actor": "player", "A_Acc": "account",
        "etc_str1": "network", "etc_num2": "level",
    })
    parties = parties.rename(columns={
        "Act_time": "time", "Log_ID": "event", "Actor": "player", "A_Acc": "account",
    })
    actions = actions.rename(columns={
        "Actor": "player", "A_Acc": "account", "Log_ID": "action",
    })
    return players, logins, parties, actions


def load_table():
    players, logins, parties, actions = load_files()
    parties = remove_unknown_players(remove_duplicates(parties))
    players = fix_missing_accounts(remove_duplicates(players), logins)
    return build_table(players, remove_duplicates(logins), parties, remove_duplicates(actions))


if __name__ == "__main__":
    table = load_table()
    table.to_csv(DATA / "player_table.csv")
    print("Players and columns:", table.shape)
    print("Missing values in each column:")
    print(table.isna().sum())
