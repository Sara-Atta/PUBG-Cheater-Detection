# Game Cheater Detection

A machine learning course project for identifying automated bot activity in Aion from gameplay behavior. The proposed topic was PUBG cheater detection. The team used Aion because it provides real gameplay logs with operator-supplied bot labels. Aion results describe Aion gameplay.

The project compares Logistic Regression, Gaussian Naive Bayes, Decision Tree, Linear SVM, Histogram Gradient Boosting, and Extra Trees. The test split holds out complete accounts. Extra Trees achieved 91.7% precision and 67.3% recall on 9,948 held-out player characters at a threshold of 0.68.

## Run the Flask demo

On Windows, install Python 3.13 or 3.14 and open [`run_app.bat`](run_app.bat). Keep the terminal open and open [localhost:5000](http://127.0.0.1:5000/) in your browser. The first run installs the pinned dependencies. The demo includes a trained model and two synthetic examples, so you can try it before downloading the training data. The score chart summarizes the held-out test predictions.

To set up and run manually in Windows PowerShell, use the repository root.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

On macOS or Linux, create the environment with `python3 -m venv .venv` and use `.venv/bin/python` for the remaining commands.

## Reproduce the training

Follow the [Aion dataset instructions](data/README.md). The raw inputs and player-level outputs live in your local working copy. From the repository root, run the following after installing the dependencies.

```powershell
.\.venv\Scripts\python.exe clean_data.py
.\.venv\Scripts\python.exe train.py
```

Training builds the player table, compares the six models, and regenerates the model and evaluation artifacts. See the [full results](reports/RESULTS.md), [notebook](notebook/Game_Cheater_Detection.ipynb), and [presentation](presentation/Game_Cheater_Detection.pptx).

## Team contributions

| Contributor | Work | Pull request |
| --- | --- | --- |
| Sara Mohamed Atta | Extra Trees, account-level split, scores and threshold, and release setup | [#1](https://github.com/Sara-Atta/PUBG-Cheater-Detection/pull/1) |
| Rodaina Haitham Mohamed | Dataset selection and evaluation charts | [#2](https://github.com/Sara-Atta/PUBG-Cheater-Detection/pull/2) |
| Sama Hassan Mohamed | SVM, Gradient Boosting, tuning, and model selection | [#3](https://github.com/Sara-Atta/PUBG-Cheater-Detection/pull/3) |
| Reem Abdelsalam Abdelsalam | Outliers and encoding | [#4](https://github.com/Sara-Atta/PUBG-Cheater-Detection/pull/4) |
| Sara Mahmoud Mohamed | Player table, scaling, class imbalance, and three baseline models | [#5](https://github.com/Sara-Atta/PUBG-Cheater-Detection/pull/5) |
| Reem Hany Salouma | Fixing missing values and removing duplicates | [#6](https://github.com/Sara-Atta/PUBG-Cheater-Detection/pull/6) |

The team shares the Flask interface. The data and original study are credited in the [dataset documentation](data/README.md).
