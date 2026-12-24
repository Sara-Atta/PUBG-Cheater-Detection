import pandas as pd


TEXT_COLUMNS = ["favorite_time", "main_network"]


def summarize_logins(logins):
    time = pd.to_datetime(logins["time"])
    logins["day"] = time.dt.date
    logins["favorite_time"] = pd.cut(
        time.dt.hour, bins=[-1, 5, 11, 17, 23],
        labels=["Night", "Morning", "Afternoon", "Evening"],
    ).astype(str)
    # The first part of the IP address, for example 112 from "112.222."
    logins["main_network"] = "net_" + logins["network"].str.split(".").str[0]

    summary = logins.groupby("player").agg(
        login_count=("time", "size"), login_days=("day", "nunique"),
        lowest_level=("level", "min"), highest_level=("level", "max"),
        network_count=("network", "nunique"),
    )
    for column in TEXT_COLUMNS:
        # Count each value, then keep the most repeated one for every player.
        counts = logins.groupby(["player", column]).size().reset_index(name="times")
        counts = counts.sort_values("times", ascending=False, kind="stable")
        summary[column] = counts.drop_duplicates("player").set_index("player")[column]
    return summary


def summarize_parties(parties):
    parties = parties.assign(day=parties["time"].str[:10])
    return parties.groupby("player").agg(
        party_events=("time", "size"), party_days=("day", "nunique"),
    )


def summarize_actions(actions):
    groups = actions.groupby("player")
    summary = pd.DataFrame({
        "total_actions": groups["count"].sum(),
        "action_types": groups["action"].nunique(),
    })
    # The share of the most repeated action. A bot often repeats the same action.
    summary["top_action_share"] = groups["count"].max() / summary["total_actions"]
    return summary


def build_table(players, logins, parties, actions):
    # A left join keeps every player. A player without a log gets missing values.
    table = players.set_index("player")
    table = table.join(summarize_logins(logins))
    table = table.join(summarize_parties(parties))
    table = table.join(summarize_actions(actions))
    # Encoding of the target: Human = 0, Bot = 1
    table["is_cheater"] = table.pop("type").map({"Human": 0, "Bot": 1})
    return table
