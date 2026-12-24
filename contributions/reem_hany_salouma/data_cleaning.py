TEXT_COLUMNS = ["favorite_time", "main_network"]


def remove_duplicates(data):
    return data.drop_duplicates()


def remove_unknown_players(parties):
    # Player 0 means that the game did not save who the player is.
    return parties[parties["player"] != 0]


def fix_missing_accounts(players, logins):
    # Account 0 means missing. The login log has the real account of the same player.
    real_accounts = logins.drop_duplicates("player").set_index("player")["account"]
    missing = players["account"] == 0
    players.loc[missing, "account"] = players.loc[missing, "player"].map(real_accounts)
    return players


def learn_fill_values(train):
    # Numbers get median and text gets the most common value.
    fill = train.drop(columns=TEXT_COLUMNS).median().to_dict()

    for column in TEXT_COLUMNS:
        fill[column] = train[column].mode()[0]

    # No party log means that the player never joined a party, so the value is 0.
    fill["party_events"] = 0
    fill["party_days"] = 0

    return fill


def fill_missing(table, rules):
    return table.fillna(rules["fill"])
