# Extra Trees, account split, and evaluation

Sara Mohamed Atta · Parts 4, 8B, and 9

The team uses the [Aion Game Bot Detection dataset](https://ocslab.hksecurity.net/Datasets/game-bot-detection). See the [dataset guide](../../data/README.md) for the source files and label counts.

## 4. Split the data

[`data_split.py`](data_split.py) stratifies by label while keeping each account in a single group. The final split had 39,791 training players and 9,948 test players, with zero shared accounts.

## 8B. Extra Trees

[`extra_trees.py`](extra_trees.py) defines the second bonus model. The classifier averages the class probabilities of 150 randomized trees. The parameter search tests two values for `max_features` and two values for `min_samples_leaf` across three grouped training folds. The selected values were 0.5 and 5, respectively. Its mean validation Average Precision was 0.812, the highest among the six models.

## 9. Scores and threshold

[`evaluation.py`](evaluation.py) computes the scores and uses out-of-fold training predictions to select a decision threshold. The selected Extra Trees threshold was 0.68.

| Threshold | Test precision | Test recall | Test F1 | Bots detected | Humans flagged |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.50 | 82.2% | 71.5% | 0.765 | 1,101 | 239 |
| 0.68 | 91.7% | 67.3% | 0.776 | 1,036 | 94 |

See the [results report](../../reports/RESULTS.md) for the comparison with the other models.
