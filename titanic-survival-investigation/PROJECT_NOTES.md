# Project Notes & Interview Study Log: Titanic Survival Investigation

## Step 0: Environment Setup & Tech Stack

### 1. Libraries Installed & What Each One Does
| Library | Plain-English Role | Why Chosen Over Alternatives |
| :--- | :--- | :--- |
| **`pandas`** | Loads `Titanic.csv` into tables (`DataFrames`), cleans missing data, and groups rows (`groupby`). | Industry standard; vectorized (bulk) operations avoid slow loops. |
| **`numpy`** | Handles fast math arrays and conditional logic (`np.where`). | Powers fast numerical calculations underneath `pandas` and `scipy`. |
| **`matplotlib`** | Core drawing engine for static charts and our programmatic flowchart (`matplotlib.patches`). | Full control over titles, labels, and high-resolution (`300 DPI`) PNG exports. |
| **`seaborn`** | Builds statistical charts (heatmaps, box plots, KDE curves) on top of `matplotlib`. | One-line multi-variable visualizations with clean statistical defaults. |
| **`scipy`** | Runs formal hypothesis tests (`chi2_contingency`, `mannwhitneyu`, `shapiro`, `kruskal`). | Proves whether chart patterns are real or random luck using $p$-values (probability of chance). |
| **`statsmodels`** | Runs exact Two-Proportion Z-Tests (`proportions_ztest`) and confidence intervals. | Best tool for comparing two exact survival percentages (e.g., Cabin vs. No Cabin). |
| **`scikit-learn`** | Runs a simple, transparent Logistic Regression baseline for Tab 4 (*What-If Explorer*). | Bridges Data Analysis into Machine Learning with readable feature weights. |
| **`plotly`** | Builds interactive hover/zoom charts for the Streamlit web dashboard. | Built-in `plotly_dark` theme matches our custom dark UI seamlessly. |
| **`streamlit`** | Turns `app.py` into a live, multi-tab interactive web app without separate HTML/CSS files. | Fast portfolio deployment with interactive sidebar filters and tabs. |
| **`ipykernel`** | Connects our isolated `venv` virtual environment to Jupyter Notebooks (`.ipynb`) in VS Code. | Ensures VS Code runs cells using our exact installed package versions. |
| **`pytest`** | Runs automated data quality Test Cases (normal, edge, and missing-value checks). | Catches silent data bugs before charts or dashboards are generated. |

### 2. Step 0 Terminal Commands Walkthrough (Cell-Wise Table)
| Command / Code Line | One-Line Plain-English Explanation |
| :--- | :--- |
| `mkdir titanic-survival-investigation` | Creates the main project folder inside your master GitHub portfolio repository. |
| `mkdir data, charts, notebooks` | Creates three subfolders to keep raw data, exported chart images, and notebooks separate. |
| `ni data\.gitkeep, charts\.gitkeep, notebooks\.gitkeep -Force` | Creates tiny hidden placeholder files so Git tracks empty folders on GitHub. |
| `python -m venv venv` | Creates an isolated Python virtual environment so project libraries don't clash with other projects. |
| `.\venv\Scripts\Activate.ps1` | Activates the virtual environment in Windows PowerShell so `pip` installs packages locally. |
| `python -m pip install --upgrade pip` | Updates Python's package installer (`pip`) to prevent download or compatibility errors. |
| `pip install <library>` | Installs each required library one by one so an internet drop never ruins the whole setup. |
| `pip freeze > requirements.txt` | Saves the exact list and versions of all installed libraries so anyone (or Streamlit Cloud) can reproduce the environment. |

### 3. Step 0 Interview Q&A Takeaways
* **Q1: Why do you create a virtual environment (`venv`) and `requirements.txt` for every project?**
  * **Answer:** *"A virtual environment isolates project dependencies so upgrading a library in one project never breaks another. Generating `requirements.txt` ensures reproducibility—any teammate or cloud server can install the exact same environment in one command."*
* **Q2: Why did you install `scipy` and `statsmodels` alongside `pandas` and `seaborn`?**
  * **Answer:** *"Charts in `seaborn` show visual patterns, while `scipy` and `statsmodels` provide statistical proof ($p$-values and test statistics) so I can confirm whether a survival gap is statistically significant or just random sample noise."*

---
