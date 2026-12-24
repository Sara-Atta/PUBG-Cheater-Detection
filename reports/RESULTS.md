# Results

**Extra Trees** is the best model. With a threshold of 0.68, on 9,948 test players from new accounts:

- It found **1,036 of 1,540** cheaters (recall 67.3%).
- **91.7%** of the flagged players were real cheaters (precision).
- It flagged **94 of 8,408** humans by mistake (1.1%).

## Cleaning

| Problem | What we found | What we did |
| --- | ---: | --- |
| Repeated party rows | 28 | Dropped |
| Party rows with unknown player (0) | 410 after dropping the repeated rows | Dropped |
| Players with missing account (0) | 20 | Filled from the login log |
| Players without a party log | 29,738 | Party values are 0 |
| Players without an action log | 59 | Median |
| Players without a login log | 6 | Median, or the most common text |
| Outliers | 10 columns, for example 3,974 in `login_count` | Clipped to the IQR limits |
| Text columns | 2 | One-hot encoding |
| Imbalance | 15.5% cheaters | Balanced class weights, equal priors in Naive Bayes |
| Different scales | All number columns | `StandardScaler` for Logistic Regression and SVM |

Clipping the outliers helped the linear models: the cross-validation score went from 0.674 to 0.718 for Logistic Regression, and from 0.659 to 0.713 for SVM.

## Model comparison

CV score is the average precision on 3 folds of the training data. The other scores are on the test players with the normal threshold of each model.

| Model | Best settings | CV score | Accuracy | Precision | Recall | F1 | ROC-AUC |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Extra Trees (bonus) | 150 trees, max_features 0.5, minimum leaf 5 | **0.812** | 0.932 | 0.822 | 0.715 | 0.765 | 0.888 |
| Gradient Boosting (bonus) | learning rate 0.1, 63 leaves | 0.810 | 0.923 | 0.761 | 0.732 | 0.746 | 0.881 |
| Decision Tree | depth 10, 50 players per leaf | 0.769 | 0.880 | 0.588 | 0.747 | 0.658 | 0.860 |
| Logistic Regression | C = 100 | 0.718 | 0.870 | 0.561 | 0.747 | 0.640 | 0.860 |
| SVM | C = 10 | 0.713 | 0.874 | 0.572 | 0.736 | 0.644 | 0.860 |
| Naive Bayes | var_smoothing = 1e-7 | 0.674 | 0.732 | 0.341 | 0.780 | 0.474 | 0.836 |

**Why Extra Trees?** It has the highest CV score, and we chose it before looking at the test scores. It also has the best test F1 and ROC-AUC. The best model from the course is the Decision Tree.

## Threshold

We found a cutoff of 0.679318 using the out-of-fold training scores at the 90% precision target. The rounded cutoff of 0.68 gave 90.03% precision on those training scores and 91.68% on the held-out test.

| Threshold | Precision | Recall | F1 | Cheaters found | Cheaters missed | Innocent players flagged |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.50 | 0.822 | 0.715 | 0.765 | 1,101 | 439 | 239 |
| **0.68** | **0.917** | 0.673 | 0.776 | 1,036 | 504 | **94** |

![Confusion matrix](confusion_matrix.png)

## Limits

- About one third of the cheaters are missed.
- The data is from one game in 2010. PUBG or a newer game needs its own data and training.
- A banned bot stops playing, so a low number of login days can be partly a result of the ban.
- A person should review a flagged player before any ban.
