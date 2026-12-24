# Dataset selection, split, and evaluation

Sara Mohamed Atta · Parts 1, 4, and 9

## 1. Dataset selection

The project uses the [Aion Game Bot Detection dataset](https://ocslab.hksecurity.net/Datasets/game-bot-detection) from Korea University’s HCRL. It contains 88 days of real gameplay, with bot labels based on the game operator’s list of banned bots. Aion provides labeled examples for the project’s binary classification task. The label is `0` for human players and `1` for bots.

| Input in the team archive | Rows | Behavior recorded |
| --- | ---: | --- |
| `data/players.csv` | 49,739 | Player labels and social interactions |
| `data/login_log.csv.xz` | 5,687,619 | Login activity |
| `data/party_log.csv` | 84,475 | Group activities |
| `data/action_counts.csv.gz` | 4,885,552 | Action frequencies |

There are 7,702 labeled bots, about 15.5% of the players. The logs require joining by player and handling duplicates, missing identifiers, and missing records. The labels describe bot activity in Aion. A study of PUBG would require labeled PUBG gameplay data.

## 4. Split the data

[`data_split.py`](data_split.py) implements `split_players(table)`. It accepts the prepared `data/player_table.csv` from the team archive, indexed by player, with `account` and `is_cheater` columns. It uses a fixed seed and stratifies the split by class while keeping all players from an account together. The account identifier is used for grouping. The training split contains 39,791 players, and the test split contains 9,948, with zero overlapping accounts. Fit preprocessing on the training data after splitting.

## 9. Scores and threshold

[`evaluation.py`](evaluation.py) reports accuracy, precision, recall, F1, ROC-AUC, and average precision. It calculates out-of-fold probabilities using account groups on the training split and selects the lowest threshold reaching 90% precision. It then evaluates that threshold on the held-out accounts.

| Decision threshold | Test precision | Test recall | Test F1 | Bots detected | Humans flagged |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.50 | 76.1% | 73.2% | 0.746 | 1,127 | 354 |
| 0.80 | 90.6% | 67.6% | 0.774 | 1,041 | 108 |

The higher threshold reduced false flags by 246 and detected 86 fewer bots on the held-out split. The scores are from the team’s trained Gradient Boosting model.
