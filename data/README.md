# Data

Source: [HCRL lab, Korea University, Game Bot Detection](https://ocslab.hksecurity.net/Datasets/game-bot-detection). The logs cover 88 days of the game Aion, from April 9 to July 5, 2010. The game company gave the list of banned bots.

## Files for retraining

Use the [HCRL download page](https://ocslab.hksecurity.net/Datasets/game-bot-detection) to obtain the academic dataset. Extract the four original CSVs listed below, flatten them into `data/hcrl/`, and keep their original names. The loader reads only the columns the project uses. Team members can copy the four prepared inputs from the team archive directly into `data/`.

From the repository root, run `python clean_data.py` and then `python train.py` using the installed environment. The Flask demo ships with the trained model and aggregate reports and can run before these setup steps.

| Our file | File in the source | Rows |
| --- | --- | ---: |
| `players.csv` | `(before) Social interaction diversity features.csv` | 49,739 |
| `login_log.csv.xz` | `(before) Player information features.csv`, without the three map location columns | 5,687,619 |
| `party_log.csv` | `(before) Group activities features.csv` | 84,475 |
| `action_counts.csv.gz` | `(before) Player actions features.csv` | 4,885,552 |

The resulting `player_table.csv` contains one row per character. The raw inputs, player table, and row-level predictions are kept locally. The included demo profiles are calculated from group summaries.

## Columns of the player table

| Column | Meaning |
| --- | --- |
| `guild_actions`, `joined_guild` | Guild activity |
| `links_126` ... `links_acha` | Number of links with other players in six interaction networks. The source gives only the codes of the networks. |
| `login_count`, `login_days` | Number of login records, and number of different days |
| `lowest_level`, `highest_level` | Player level in the period |
| `network_count` | Number of different networks (first part of the IP address) |
| `favorite_time` | Night, Morning, Afternoon or Evening |
| `main_network` | The most used network |
| `party_events`, `party_days` | Party activity |
| `total_actions`, `action_types` | Number of actions, and number of different actions |
| `top_action_share` | Share of the most repeated action |
| `is_cheater` | Target: 0 = Human, 1 = Bot |

The names of the level and network columns are our reading of the source columns `etc_num2` and `etc_str1`. The level goes from 1 to 55 and never goes down for any player.

## The label

The source has two label columns that do not agree. The file with the action features marks 6,250 bots. The file we use marks **7,702**, which is the same number as the HCRL page and the research paper.

## Paper

[Kang, A. R., Jeong, S. H., Mohaisen, A., & Kim, H. K. (2016). Multimodal game bot detection using user behavioral characteristics. SpringerPlus 5, 523.](https://doi.org/10.1186/s40064-016-2122-8)
