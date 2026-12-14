# Project Notes & Interview Study Log: Titanic Survival Investigation

## Step 0: Environment Setup & Tech Stack

### 1. Libraries Installed & What Each One Does
| Library | Role | Why Chosen Over Alternatives |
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

### 2. Step 0 Terminal Commands Walkthrough
| Command / Code Line | One-Line Explanation |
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



## Step 0.5: Modular Dark-Theme Architecture (`.streamlit/config.toml` & `theme_utils.py`)

### 1. What We Built & Why
* **Problem Solved:** When a user's Windows or web browser is set to Light Mode, Streamlit's default theme engine overrides custom CSS and turns dropdown menus, clear-all (`x`) buttons, and chart backgrounds bright white—making text invisible.
* **Two-Layer Solution:**
  1. **`.streamlit/config.toml` (Configuration File):** A built-in Streamlit settings file using TOML (Tom's Obvious Minimal Language—a simple key-value configuration format) that locks Streamlit's core React theme engine to `base = "dark"` across local machines and Streamlit Community Cloud.
  2. **`theme_utils.py` (Reusable Helper Module):** A standalone Python utility file containing `apply_dark_theme()` (custom CSS for KPI cards, active cyan tabs, and buttons) and `style_plotly_dark(fig)` (forces visible gridlines and bright axis labels on Plotly charts). Separating styling into `theme_utils.py` keeps the main `app.py` clean and makes the theme reusable across future portfolio projects.

### 2. Code & Configuration Walkthrough Table
| File & Code Line | One-Line Explanation |
| :--- | :--- |
| **`.streamlit/config.toml`** | |
| `[theme]` | Tells Streamlit that the settings below control the visual theme of the web app. |
| `base = "dark"` | Forces Streamlit's core engine into Dark Mode regardless of the user's browser or OS theme. |
| `primaryColor = "#00D4FF"` | Sets Electric Cyan (`#00D4FF`) as the default highlight color for sliders, toggles, and active controls. |
| `backgroundColor = "#0E1117"` | Locks the main page background to Deep Obsidian (`#0E1117`). |
| `secondaryBackgroundColor = "#161B22"` | Locks the sidebar and input widgets to Dark Slate (`#161B22`). |
| `textColor = "#F0F6FC"` | Sets crisp Off-White (`#F0F6FC`) as the default text color for high contrast. |
| **`theme_utils.py`** | |
| `def apply_dark_theme():` | Defines a reusable function that injects custom CSS styling into any Streamlit app. |
| `st.markdown("""<style>...</style>""", unsafe_allow_html=True)` | Allows raw CSS styling inside Streamlit (`unsafe_allow_html=True` tells Streamlit to render the HTML/CSS tags instead of printing them as plain text). |
| `[data-testid="stMetric"] { border-left: 4px solid #00D4FF; }` | Styles KPI metric cards with a dark background and a 4-pixel cyan accent bar on the left. |
| `.stTabs [aria-selected="true"] { background-color: #00D4FF !important; }` | Highlights whichever tab is currently clicked in bright cyan (`!important` overrides default styles). |
| `def style_plotly_dark(fig, x_title="", y_title=""):` | Defines a helper function that standardizes dark backgrounds, gridlines, and axis labels on any Plotly chart. |
| `fig.update_layout(template="plotly_dark", ...)` | Applies Plotly's dark template while explicitly setting visible gridlines (`#30363D`) and readable axis titles (`#F0F6FC`). |

### 3. Step 0.5 Interview Q&A Takeaways
* **Q1: Why did you separate `theme_utils.py` and `.streamlit/config.toml` instead of putting all styling inside `app.py`?**
  * **Answer:** *"Following modular software design (separating UI styling from data logic) keeps `app.py` clean, readable, and easy to maintain. Setting `base = 'dark'` in `.streamlit/config.toml` locks the theme at the engine level so browser light/dark settings never break widget contrast, while `theme_utils.py` can be reused across multiple portfolio dashboards."*
* **Q2: What does `unsafe_allow_html=True` do in `st.markdown()`, and when is it safe to use?**
  * **Answer:** *"By default, Streamlit escapes HTML/CSS for security. Setting `unsafe_allow_html=True` lets us inject custom CSS rules—and it is completely safe here because we are only rendering our own hardcoded CSS styles, never untrusted user input."*

  
  ## Phase 1 (Setup): Notebook Architecture — Cell 1 & Cell 2

### 1. What We Built & Why
* **Cell 1 (Master Library Imports):** Imported every Python library required for data cleaning (`pandas`, `numpy`), static visualizations and flowcharts (`matplotlib`, `seaborn`), and statistical hypothesis testing (`scipy.stats`, `statsmodels`) in the very first code cell. Keeping the project strictly focused on **Data Analysis + Probability & Statistics** (without unnecessary Machine Learning packages) keeps dependencies clean and transparent.
* **Cell 2 (Global Design System & Folder Paths):** Configured relative folder paths (`../data` and `../charts`), defined a unified project color palette (`PALETTE`), locked in publication-ready `300 DPI` (dots per inch—print-sharp image resolution) defaults via `plt.rcParams` (runtime configuration parameters—global styling rules), and built a reusable `save_chart()` helper function so every figure exports automatically to `charts/`.

### 2. Code Walkthrough Table (Cell 1 & Cell 2)
| Cell & Code Line | One-Line Explanation |
| :--- | :--- |
| **Cell 1: Master Imports** | |
| `import os, warnings, numpy as np, pandas as pd` | Loads file-path utilities (`os`), warning filters, fast numerical arrays (`numpy`), and data tables (`pandas`). |
| `import matplotlib.pyplot as plt, matplotlib.patches as patches` | Loads Python's core plotting engine and shape-drawing tools (`patches`) needed to draw our pipeline flowchart. |
| `import seaborn as sns` | Loads statistical charting tools (heatmaps, box plots, KDE curves) built on top of `matplotlib`. |
| `from scipy.stats import chi2_contingency, mannwhitneyu, kruskal, shapiro, pearsonr, spearmanr` | Imports the exact statistical hypothesis tests needed to prove whether survival patterns are real or random chance. |
| `from statsmodels.stats.proportion import proportions_ztest` | Imports the Two-Proportion Z-Test to compare exact survival percentages between two passenger subgroups. |
| `warnings.filterwarnings("ignore", category=FutureWarning)` | Hides minor library version notices so notebook outputs stay clean while keeping real errors visible. |
| **Cell 2: Design System & Paths** | |
| `DATA_DIR = os.path.join("..", "data")` | Points one folder up (`..`) from `notebooks/` to locate `data/` reliably across Windows, Mac, and Linux. |
| `os.makedirs(CHARTS_DIR, exist_ok=True)` | Automatically creates the `charts/` folder if it is missing without throwing an error if it already exists (`exist_ok=True`). |
| `PALETTE = {"primary_cyan": "#00A8CC", ...}` | Centralizes all project colors in one dictionary so every chart matches our Streamlit dashboard theme. |
| `plt.rcParams.update({"savefig.dpi": 300, ...})` | Sets global defaults so every chart exports at 300 DPI with bold titles, readable axis labels, and dashed gridlines. |
| `def save_chart(fig, filename):` | Defines a helper function that saves any chart directly into `../charts/` and prints a confirmation message. |
| `pd.set_option("display.max_columns", None)` | Prevents `pandas` from hiding middle columns with `...` when displaying wide tables. |

### 3. Cell 1 & Cell 2 Interview Q&A Takeaways
* **Q1: Why do you place all library imports in Cell 1 instead of importing libraries right before the cell where you use them?**
  * **Answer:** *"Putting all imports in Cell 1 follows clean software engineering standards (PEP 8). Anyone reviewing the notebook on GitHub immediately sees the full tech stack, and it prevents hidden `NameError` or `ModuleNotFoundError` surprises halfway through execution."*
* **Q2: Why use `os.path.join("..", "charts")` instead of writing `"../charts/"` as a plain text string?**
  * **Answer:** *"Different operating systems use different folder slashes (Windows uses `\`, while Linux and macOS use `/`). `os.path.join()` automatically builds the right path for whatever operating system runs the code."*
* **Q3: Why set `savefig.dpi = 300` and define a global color palette dictionary?**
  * **Answer:** *"Default 72–100 DPI charts look blurry when embedded in GitHub `README.md` files, PDFs, or LinkedIn posts. Setting 300 DPI globally with a centralized color palette guarantees print-sharp, brand-consistent visuals across the entire project."*


  ## Phase 1 (Audit): Dataset Introduction & Anomaly Check — Cell 3

### 1. What We Built & Why
* **Safe Raw Copy (`df_raw.copy()`):** Loaded `Titanic.csv` (**891 rows × 12 columns**) into `df_raw` and created a working copy `df` so we never accidentally overwrite the original raw data.
* **Missingness Audit:** Found **0 exact duplicate rows** and 100% unique `PassengerId` keys, with missing values isolated in three columns:
  * `Cabin`: **687 missing (77.10%)** — too incomplete to guess exact cabin numbers, so we will convert it into `Has_Cabin` (`1`/`0`) and `Deck` (`A`–`G` or `Unknown`).
  * `Age`: **177 missing (19.87%)** — requires context-aware group median imputation (`Title + Pclass`).
  * `Embarked`: **2 missing (0.22%)** — easily filled using the mode (most frequent port).
* **Hidden Domain Anomalies Caught:**
  * **15 passengers** had `Fare == $0.00` (complimentary/employee tickets—not blank `NaN` cells, yet they pull down average fare calculations).
  * **7 infants** had fractional ages (`Age < 1.0`, such as `0.42` years $\approx$ 5 months).
  * **344 passengers** shared a `Ticket` number with at least one other traveler (**681 unique tickets** across 891 passengers), proving that `Fare` stores the **group ticket total**, not the individual price!

### 2. Code Walkthrough Table (Cell 3)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `df_raw = pd.read_csv(RAW_DATA_PATH); df = df_raw.copy()` | Loads raw CSV data and creates a safe working copy so the original stays untouched. |
| `df.duplicated().sum()` | Counts exact duplicate rows across all 12 columns (confirmed `0` duplicates). |
| `df['PassengerId'].nunique()` | Verifies that every passenger has a unique ID (`891` unique keys). |
| `audit_df = pd.DataFrame({"Missing_Pct (%)": (df.isnull().mean() * 100).round(2), ...})` | Builds a unified audit table combining data types, missing counts, missing percentages, and unique values. |
| `df.describe().T` / `df.describe(include="object").T` | Transposes (`.T`) numerical and text summary tables so all columns read cleanly top-to-bottom. |
| `(df["Fare"] == 0).sum()` | Catches disguised zero-fare records (`15` rows) that `.isnull()` would miss. |
| `df["Ticket"].duplicated(keep=False).sum()` | Counts all passengers (`344` rows) sharing a ticket number with someone else (`keep=False` marks every copy, not just the second one). |

### 3. Cell 3 Interview Q&A Takeaways
* **Q1: Why did you check `Ticket.nunique()` (681) against total rows (891) during your initial audit?**
  * **Answer:** *"Because in many ticketing datasets, `Fare` represents the combined transaction price for everyone on the same booking. Discovering that 344 passengers shared tickets told me immediately that raw `Fare` overstates individual wealth—so I engineered `Fare_Per_Person` in Phase 2."*
* **Q2: Why transpose `.describe()` with `.T`?**
  * **Answer:** *"When a table has 12+ columns, `.T` flips columns into rows so quartiles (`25%`, `50%`, `75%`), min, and max align vertically without horizontal scrolling."*


  ## Phase 1 (Cleaning & QA): Context-Aware Imputation & Automated Test Cases — Cell 5

### 1. What We Built & Why
* **Upgraded `Age` Imputation (2-Step Fallback):** Extracted `Title_Raw` from `Name` so missing ages are imputed first using the median of **`['Title_Raw', 'Pclass']`** (ensuring missing `'Master'` boys receive a child's median age rather than an adult man's age), with a fallback to **`['Sex', 'Pclass']`** for any rare title without a group median.
* **Clean `Embarked` Imputation:** Filled the 2 missing embarkation records with the mode (`'S'` — Southampton) using direct column assignment (`df['Embarked'] = df['Embarked'].fillna(...)`) to prevent Pandas chained-assignment warnings.
* **Smart `Cabin` Transformation:** Converted `Cabin` (77.1% missing) into a binary indicator `Has_Cabin` (`1` vs. `0`) and extracted `Deck` (`A`–`G`, `'T'`, or `'Unknown'`), then dropped the raw `Cabin` text column so zero `NaN` (blank) values remain.
* **Automated Quality Assurance Test Cases (`TC-01` to `TC-05`):** Built 5 automated `assert` checks covering null counts, row preservation (`891` rows), edge-case child age bounds (`Master` imputed `< 15` years), realistic age range `(0, 80]`, and binary encoding `{0, 1}`.

### 2. Code Walkthrough Table (Cell 5)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `df["Title_Raw"] = df["Name"].str.extract(r",\s*([^\.]+)\.")[0].str.strip()` | Extracts each passenger's social title (e.g., `Mr`, `Mrs`, `Miss`, `Master`) between the comma and period in `Name`. |
| `df["Age"] = df["Age"].fillna(df.groupby(["Title_Raw", "Pclass"])["Age"].transform("median"))` | Fills missing `Age` values using the median age of passengers sharing the exact same title and ticket class. |
| `df["Age"] = df["Age"].fillna(df.groupby(["Sex", "Pclass"])["Age"].transform("median"))` | Applies a fallback median by gender and class if any rare title had zero known ages in that class. |
| `df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])` | Fills the 2 missing embarkation values with the most common port (`'S'`) without `inplace=True` warnings. |
| `df["Has_Cabin"] = df["Cabin"].notnull().astype(int)` | Creates a binary flag (`1` if a cabin was recorded, `0` if missing) to capture deck/wealth access. |
| `df["Deck"] = df["Cabin"].apply(lambda x: str(x)[0] if pd.notnull(x) else "Unknown")` | Extracts the first letter of the cabin code (`A`–`G`, `T`) or labels missing entries as `'Unknown'`. |
| `assert (df.isnull().sum().sum() == 0), "FAILED: Missing values still exist!"` | Halts execution automatically if any missing values remain anywhere in the dataset after cleaning. |

### 3. Cell 5 Interview Q&A Takeaways
* **Q1: Why is imputing `Age` by `['Title', 'Pclass']` superior to imputing by `['Sex', 'Pclass']`?**
  * **Answer:** *"Grouping only by `Sex` and `Pclass` mixes young boys (`Master`) with adult men (`Mr`), artificially inflating a missing boy's age from roughly 6 years old to 25. Including `Title` preserves age-linked social roles while `Pclass` accounts for socioeconomic differences."*
* **Q2: Why add automated `assert` test cases inside an exploratory analysis notebook?**
  * **Answer:** *"Automated test cases act as quality gates—verifying null counts, row integrity, edge cases, and valid value ranges immediately after cleaning so silent data bugs never corrupt downstream hypothesis tests or dashboards."*