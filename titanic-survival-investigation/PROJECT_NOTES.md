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


  ## Phase 1 (Anomaly Fix & Features): Hidden $0 Fares & Family Features — Cell 6

### 1. What We Built & Why
- **Flag & Fix Hidden `$0` Fares:** Created a binary flag `Is_Zero_Fare` (`1` if the original fare was `$0.00`, else `0`) to keep the anomaly transparent, then replaced all **`15` zero-fare records** with the **median (middle value) fare of each passenger's `Pclass`**, calculated strictly from paying passengers (`Fare > 0`).
- **Family & Solo Traveler Features:**
  - **`Family_Size`:** Calculated as `SibSp + Parch + 1` (siblings/spouses + parents/children + the passenger themselves) to measure total traveling party size.
  - **`Is_Alone`:** Binary indicator (`1` if `Family_Size == 1`, else `0`) to cleanly isolate solo travelers from family groups for Phase 2 hypothesis testing.
- **Automated Quality Assurance Test Cases (`TC-06` to `TC-08`):** Extended our `assert` quality gates to verify that zero `$0` fares remain, the `Is_Zero_Fare` flag matches the original anomaly count, `Family_Size >= 1` for every row, and `Is_Alone` is strictly binary `{0, 1}`.

### 2. Code Walkthrough Table (Cell 6)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `zero_fare_count = (df["Fare"] == 0).sum()` | Counts the exact number of hidden `$0` fare rows (`15`) before modifying the column. |
| `df["Is_Zero_Fare"] = (df["Fare"] == 0).astype(int)` | Creates a binary flag (`1` for original `$0` fare, `0` otherwise) so imputation stays transparent. |
| `pclass_fare_medians = df.loc[df["Fare"] > 0].groupby("Pclass")["Fare"].median()` | Computes the typical ticket price per class using only paying passengers (`Fare > 0`). |
| `df["Fare"] = df.apply(lambda row: pclass_fare_medians[row["Pclass"]] if row["Fare"] == 0 else row["Fare"], axis=1)` | Replaces each `$0` fare with the median fare of that passenger's exact ticket class. |
| `df["Family_Size"] = df["SibSp"] + df["Parch"] + 1` | Combines siblings/spouses (`SibSp`), parents/children (`Parch`), and the passenger (`+ 1`). |
| `df["Is_Alone"] = (df["Family_Size"] == 1).astype(int)` | Flags solo travelers as `1` and anyone traveling with family as `0`. |
| `assert (df["Fare"] > 0).all() and (df["Is_Zero_Fare"].sum() == zero_fare_count)` | Halts execution automatically if any `$0` fare remains or if the flag count drifts. |

### 3. Cell 6 Interview Q&A Takeaways
- **Q1: Why did you calculate `pclass_fare_medians` using only `Fare > 0` rows instead of the whole column?**
  - **Answer:** *"Including the `$0` records when computing the median would artificially pull down the replacement value—especially in smaller classes. Filtering to `Fare > 0` ensures we impute a realistic ticket price paid by actual passengers in that class."*
- **Q2: Why keep the `Is_Zero_Fare` column after fixing those `$0` fares?**
  - **Answer:** *"Imputation cleans the math so averages and statistical tests aren't distorted, while the binary flag preserves the original data signal. If a stakeholder asks which rows were imputed—or wants to test whether crew/complimentary ticket holders survived differently—the flag is right there."*


  ## Phase 1 (Verification & Export): Age Distribution Check & Clean CSV — Cell 7

### 1. What We Built & Why
- **Before vs. After Visual Check (`02_age_imputation_check.png`):** Plotted the raw `Age` distribution (`n = 714`) side by side with the imputed `Age` distribution (`n = 891`) using histograms with KDE (smooth density) curves and dashed median lines. This visually proves that our 2-step `[Title_Raw, Pclass]` median imputation preserved the natural bell shape and real median instead of creating an artificial spike.
- **Locked Clean Dataset (`titanic_cleaned.csv`):** Exported the verified DataFrame (with zero `NaN`s, `$0` fares fixed, `Has_Cabin`, `Deck`, `Family_Size`, and `Is_Alone`) to `../data/titanic_cleaned.csv` so Phase 2 EDA and the Streamlit dashboard (`app.py`) read directly from one clean source of truth.

### 2. Code Walkthrough Table (Cell 7)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `fig, axes = plt.subplots(1, 2, figsize=(13, 5), sharey=True)` | Creates two side-by-side panels that share the same vertical y-axis scale for an honest visual comparison. |
| `sns.histplot(..., kde=True, bins=30, ...)` | Draws a histogram of ages with a smooth KDE curve overlaid to show the overall distribution shape. |
| `axes[0].axvline(df_raw["Age"].median(), linestyle="--")` | Draws a dashed reference line marking the exact median age before and after imputation. |
| `save_chart(fig, "02_age_imputation_check.png")` | Exports the figure at print-sharp 300 DPI into `../charts/` using our Cell 2 helper function. |
| `CLEAN_DATA_PATH = os.path.join(DATA_DIR, "titanic_cleaned.csv")` | Builds an OS-safe relative path for saving the cleaned dataset in `../data/`. |
| `df.to_csv(CLEAN_DATA_PATH, index=False)` | Saves the cleaned DataFrame without writing an extra unnamed row-index column. |

### 3. Cell 7 Interview Q&A Takeaways
- **Q1: Why set `sharey=True` when comparing two histograms side by side?**
  - **Answer:** *"If each chart auto-scales its own y-axis, a big spike in missing-value replacements can look smaller than it really is. Sharing the y-axis guarantees a fair, apples-to-apples visual comparison."*
- **Q2: Why use `index=False` in `df.to_csv()`?**
  - **Answer:** *"Without `index=False`, pandas writes the row numbers as an unnamed first column (`Unnamed: 0`), which clutters the dataset when reloading it later in the notebook or in `app.py`."*


  ## Phase 2 (Feature Engineering): Individual Fare, Clean Titles & Age Brackets — Cell 8

### 1. What We Built & Why
- **`Ticket_Group_Size` & `Fare_Per_Person`:** Solved the **344 shared-ticket anomaly** found in Cell 3. Because raw `Fare` stores the combined price for everyone sharing a `Ticket` number, dividing `Fare` by `Ticket_Group_Size` gives each passenger's true individual ticket cost.
- **Standardized `Title` (5 Buckets):** Grouped rare titles (such as `Dr`, `Rev`, `Col`, `Lady`) into `'Rare'` and standardized French equivalents (`Mlle`/`Ms` → `'Miss'`, `Mme` → `'Mrs'`). This gives statistical tests like Chi-Square large enough sample sizes per category.
- **Interpretable `Age_Group`:** Binned continuous `Age` into four readable life stages (`Child (0-12)`, `Teen (13-18)`, `Adult (19-60)`, `Senior (60+)`) to test the "women and children first" hypothesis clearly.
- **Automated Verification (`TC-09` & `TC-10`) + Rounding Tolerance Fix:** Verified that `0 < Fare_Per_Person <= Fare + 0.01` for every row and that `Title` has exactly 5 clean categories with zero missing values.
  - **Bug Caught & Fixed:** An initial `AssertionError` fired on `Fare_Per_Person <= Fare` because raw Titanic fares contain up to 4 decimal places (e.g., `7.8958`, from old British currency conversions). Rounding `Fare_Per_Person` to 2 decimal places (`7.90`) exceeded the unrounded `Fare` by less than a penny (`0.0042`). Adding a `+ 0.01` (1-cent) tolerance fixed the test cleanly without sacrificing data integrity.

### 2. Code Walkthrough Table (Cell 8)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `df["Ticket_Group_Size"] = df.groupby("Ticket")["Ticket"].transform("count")` | Counts how many passengers share the exact same ticket number and broadcasts that count to every row in the group. |
| `df["Fare_Per_Person"] = (df["Fare"] / df["Ticket_Group_Size"]).round(2)` | Divides group ticket price by group size and rounds to 2 decimal places for each passenger's real individual fare. |
| `df["Title"] = df["Title_Raw"].map(title_mapping).fillna("Rare")` | Maps standard/equivalent titles and puts all uncommon titles into a single `'Rare'` bucket. |
| `pd.cut(df["Age"], bins=age_bins, labels=age_labels, include_lowest=True)` | Splits continuous ages into ordered, human-readable age brackets. |
| `tc9_pass = (df["Fare_Per_Person"] > 0).all() and (df["Fare_Per_Person"] <= df["Fare"] + 0.01).all()` | Verifies that every individual fare is positive and never exceeds the raw ticket total beyond a 1-cent rounding tolerance. |
| `assert tc10_pass, "FAILED: Title grouping mismatch!"` | Halts execution automatically if `Title` contains unexpected categories or missing values. |

### 3. Cell 8 Interview Q&A Takeaways
- **Q1: Why use `.transform("count")` instead of a regular `.groupby().count()`?**
  - **Answer:** *"A regular `groupby().count()` shrinks the table down to one row per ticket. Using `.transform("count")` keeps all 891 rows intact and attaches the ticket's group size directly back to each passenger so we can divide `Fare` cleanly in one line."*
- **Q2: Why group rare titles into `'Rare'` instead of leaving all 17 raw titles separate?**
  - **Answer:** *"Many titles like `Jonkheer`, `Capt`, or `Countess` only appear once or twice. Small group sizes break Chi-Square test assumptions (expected counts < 5) and clutter charts, whereas 5 balanced groups give clean, reliable statistics."*
- **Q3: Why did your `TC-09` assertion require a `+ 0.01` tolerance?**
  - **Answer:** *"Raw Titanic fares include up to 4 decimal places from old British pounds/shillings/pence conversions (like `7.8958`). When you round `Fare_Per_Person` to 2 decimal places (`7.90`), it can sit a fraction of a cent above the unrounded `Fare`. Adding `+ 0.01` handles floating-point and currency rounding properly in automated data tests."*

  ## Phase 2 (Univariate EDA): Survival Overview Dashboard — Cell 9

### 1. What We Built & Why
- **Overall Baseline:** Printed the headline dataset baseline (**342 survived / 38.38%** vs. **549 perished / 61.62%**) so every subgroup rate can be compared against the ship-wide average.
- **2×2 Executive Visual Overview (`03_univariate_survival_overview.png`):** Combined the four core demographic/ticket dimensions into one clean, print-sharp (`300 DPI`) figure:
  - **Panel A (Outcome Count):** Confirms moderate class imbalance (more perished than survived).
  - **Panel B (Sex):** Shows a massive gap favoring female passengers (**74.2%** vs. **18.9%** for males).
  - **Panel C (Pclass):** Reveals a clear socioeconomic gradient (**63.0%** in 1st Class → **47.3%** in 2nd → **24.2%** in 3rd).
  - **Panel D (Embarked):** Highlights **Cherbourg (C)** passengers surviving at a higher rate (**55.4%**) than Queenstown (Q) or Southampton (S) — likely linked to a higher share of 1st-class travelers boarding at Cherbourg.

### 2. Code Walkthrough Table (Cell 9)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `overall_survival = df["Survived"].mean() * 100` | Takes the mean of a binary `0/1` column to get the exact survival percentage directly. |
| `fig, axes = plt.subplots(2, 2, figsize=(13, 9))` | Creates a clean 2-row by 2-column grid of subplots for side-by-side storytelling. |
| `df.groupby("Sex")["Survived"].mean() * 100` | Computes the survival rate percentage inside each category (`female`, `male`). |
| `axes[0, 1].set_ylim(0, 100)` | Locks percentage axes to a fixed `0–100%` scale so survival gaps are never visually exaggerated. |
| `axes[...].text(..., f"{h:.1f}%", ha="center")` | Adds exact percentage data labels directly above each bar for instant readability. |
| `save_chart(fig, "03_univariate_survival_overview.png")` | Exports the dashboard at 300 DPI into `../charts/` using our Cell 2 helper function. |

### 3. Cell 9 Interview Q&A Takeaways
- **Q1: Why does `.mean()` on the `Survived` column give the exact survival rate?**
  - **Answer:** *"Because `Survived` is binary (`1` = survived, `0` = perished). The sum equals the total survivors, and dividing by total rows gives the proportion—which is the exact mathematical definition of the arithmetic mean."*
- **Q2: Why lock the y-axis to `set_ylim(0, 100)` on percentage bar charts?**
  - **Answer:** *"Auto-scaled percentage axes can make a small gap look dramatic or hide how far a group is from 100%. Fixing the range from 0% to 100% ensures honest, comparable visual proportions across all panels."*


  ## Phase 2 (Bivariate EDA): Engineered Survival Drivers — Cell 10

### 1. What We Built & Why
- **2×2 Bivariate Dashboard (`04_bivariate_survival_drivers.png`):** Visualized how our newly engineered features from Phase 1 and Cell 8 (`Age_Group`, `Title`, `Family_Size`, and `Has_Cabin`) relate directly to survival:
  - **Panel A (`Age_Group`):** Tests the *"women and children first"* rule—children (`0–12`) show a noticeably higher survival rate than adults and seniors.
  - **Panel B (`Title`):** Exposes the sharpest separation in the entire dataset—`Mrs`, `Miss`, and `Master` (young boys) survived far more often than adult men (`Mr`).
  - **Panel C (`Family_Size`):** Reveals a clear non-linear "sweet spot"—small families (`2–4` people) survived much more often than solo travelers (`1`) or very large families (`5+`).
  - **Panel D (`Has_Cabin`):** Confirms our Cell 5 intuition—passengers with a recorded cabin survived at roughly **double** the rate of passengers without one (a strong proxy for upper-deck access and wealth).

### 2. Code Walkthrough Table (Cell 10)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `df.groupby("Age_Group", observed=False)["Survived"].mean() * 100` | Calculates survival % per age bracket (`observed=False` avoids pandas categorical groupby warnings). |
| `title_order = ["Mrs", "Miss", "Master", "Rare", "Mr"]` | Sorts titles from highest to lowest survival rate for cleaner visual storytelling. |
| `df.groupby("Title")["Survived"].mean().reindex(title_order) * 100` | Reorders the grouped survival series to match our custom `title_order` list. |
| `df.groupby("Family_Size")["Survived"].mean() * 100` | Computes survival % for each exact traveling party size (1 through 11). |
| `df.groupby("Has_Cabin")["Survived"].mean() * 100` | Compares survival rates between passengers with and without a recorded cabin number. |
| `save_chart(fig, "04_bivariate_survival_drivers.png")` | Exports the 2×2 figure at print-sharp 300 DPI into `../charts/`. |

### 3. Cell 10 Interview Q&A Takeaways
- **Q1: Why did `Family_Size` show a non-linear pattern (best at 2–4, worse at 1 and 5+)?**
  - **Answer:** *"Solo travelers (`1`) had no one to help them navigate or look out for them, while large families (`5+`) were heavily concentrated in 3rd Class and struggled to stay together during evacuation. Small families (`2–4`) had mutual support without coordination bottlenecks."*
- **Q2: Why did you pass `observed=False` inside `groupby("Age_Group")`?**
  - **Answer:** *"Because `Age_Group` was created with `pd.cut()`, making it a categorical column. Passing `observed=False` keeps all defined brackets visible and silences the upcoming pandas FutureWarning."*


  ## Phase 2 (Multivariate & Distributions): Correlation Heatmap & Continuous Spread — Cell 11

### 1. What We Built & Why
- **3-Panel Analytical Figure (`05_correlation_and_distributions.png`):**
  - **Panel A (Correlation Heatmap):** Measures linear relationships (`-1` to `+1`) across all numeric features. Highlights that **`Has_Cabin`** (`+0.32`) and **`Fare_Per_Person`** (`+0.25`) have the strongest positive linear links with `Survived`, while **`Pclass`** (`-0.34`, lower number = higher class) and **`Is_Alone`** (`-0.20`) show negative links. Also surfaces expected multicollinearity (e.g., `Pclass` vs. `Has_Cabin` / `Fare_Per_Person`).
  - **Panel B (`Age` KDE by Survival):** Overlays smooth density curves for survivors vs. non-survivors, clearly showing a survival bump for young children (`Age < 10`).
  - **Panel C (`Fare_Per_Person` Box Plot, Log Scale):** Compares the median and spread of individual fares between survivors and non-survivors. Using a logarithmic y-axis (`set_yscale("log")`) prevents a handful of extreme `$500+` luxury tickets from squishing the rest of the box plot flat.

### 2. Code Walkthrough Table (Cell 11)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `corr_matrix = df[corr_cols].corr()` | Computes pairwise Pearson correlation coefficients (`-1` to `+1`) across selected numeric features. |
| `sns.heatmap(..., annot=True, fmt=".2f", cmap="coolwarm", center=0)` | Draws a color-coded matrix centered at `0` (neutral) so positive and negative correlations pop instantly. |
| `gridspec_kw={"width_ratios": [1.35, 1, 1]}` | Gives the correlation heatmap slightly more horizontal width so numbers inside cells never crowd. |
| `sns.kdeplot(..., fill=True, alpha=0.35)` | Draws semi-transparent overlapping density curves to compare `Age` distributions cleanly. |
| `axes[2].set_yscale("log")` | Applies a logarithmic scale to `Fare_Per_Person` so extreme outliers don't hide median/quartile differences. |
| `save_chart(fig, "05_correlation_and_distributions.png")` | Exports the 3-panel figure at print-sharp 300 DPI into `../charts/`. |

### 3. Cell 11 Interview Q&A Takeaways
- **Q1: Why is `Pclass` negatively correlated with `Survived` (`-0.34`)?**
  - **Answer:** *"Because `Pclass` is numbered `1` for 1st Class (wealthiest) and `3` for 3rd Class (lowest). As the class number goes **up** (`1 → 3`), survival rate goes **down** (`63% → 24%`), which mathematically produces a negative correlation."*
- **Q2: Why did you plot `Fare_Per_Person` on a log scale?**
  - **Answer:** *"Titanic fares are heavily right-skewed—most passengers paid under `$30`, while a few paid over `$250–$500`. On a linear scale, the boxes get crushed at the bottom; a log scale spreads out the lower range so the median shift between survivors and non-survivors is easy to read."*


  ## Phase 3 (Expanded EDA Bank — Part 1): Questions Q1 to Q5 — Cell 12

### 1. What We Built & Why
- **`Travel_Group` Feature:** Added the Blueprint's 3-tier family bucket (`Solo (1)`, `Small Family (2-4)`, `Large Family (5+)`) to test the inverted-U survival curve cleanly.
- **Q1 (Gender Odds Ratio):** Quantified the exact **odds ratio** (how many times higher the survival odds are for one group compared to another) between females and males (`odds_female / odds_male`).
- **Q2 (Class Hierarchy):** Summarized exact counts and survival percentages across 1st, 2nd, and 3rd Class.
- **Q3 (Children Priority by Class):** Checked whether *"women and children first"* applied equally to **3rd-class children** or favored 1st- and 2nd-class children.
- **Q4 (True Individual Fare):** Compared median raw `Fare` against our engineered `Fare_Per_Person` across survivors vs. non-survivors to prove why fixing shared tickets prevents overstating individual wealth.
- **Q5 (Inverted-U Curve):** Confirmed why small families (`2–4`) outperform both solo travelers (`1`) and large families (`5+`).

### 2. Code Walkthrough Table (Cell 12)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `pd.cut(df["Family_Size"], bins=[0, 1, 4, 20], labels=...)` | Groups numeric `Family_Size` into 3 clean categories: Solo, Small Family, and Large Family. |
| `odds_ratio_fm = (f_surv / f_died) / (m_surv / m_died)` | Calculates the exact female-to-male survival odds ratio from the contingency table. |
| `df[df["Age_Group"] == "Child (0-12)"].groupby("Pclass")["Survived"].agg(...)` | Filters strictly to children (`0–12`) to test class inequality during evacuation. |
| `df.groupby("Survived")[["Fare", "Fare_Per_Person"]].median().round(2)` | Compares median raw ticket totals against true per-person ticket costs by outcome. |
| `save_chart(fig, "06_eda_q1_to_q5.png")` | Saves the Q3 & Q5 visual summary at 300 DPI into `../charts/`. |

### 3. Cell 12 Interview Q&A Takeaways
- **Q1: What is the difference between a survival *rate* and an *odds ratio*?**
  - **Answer:** *"A survival rate is a probability (`survived / total`), while odds compare survivors to non-survivors (`survived / perished`). The odds ratio divides female survival odds by male survival odds to give one clear multiplier showing how strongly gender favored survival."*



  ## Phase 3 (Expanded EDA Bank — Part 2): Questions Q6 to Q10 — Cell 13

### 1. What We Built & Why
- **Q6 (Granular Titles — `Title_Group`):** Split the old `'Rare'` bucket into **`Officer/Professional`** (`Capt`, `Col`, `Major`, `Dr`, `Rev`) vs. **`Royalty/Nobility`** (`Lady`, `Countess`, `Sir`, `Don`, `Jonkheer`, `Dona`) to see whether social status or duty affected survival differently.
- **Q7 (`Has_Cabin` Inside Each Class):** Controlled for `Pclass` by checking cabin vs. no-cabin survival **within the same class**, isolating whether having a recorded cabin actually boosted survival beyond ticket class alone.
- **Q8 (Top-Decile Luxury Exceptions):** Isolated the top 10% highest `Fare_Per_Person` payers (`.quantile(0.90)`) to verify that money did not guarantee survival—and printed the exact exceptions who perished.
- **Q9 (`3×3 Embarked × Pclass` Annotated Heatmap):** Explained *why* Cherbourg (C) outperformed Southampton (S) and Queenstown (Q) by displaying both survival % and passenger counts (`n=...`) inside every Port × Class cell.
- **Q10 (Gender vs. Wealth Showdown):** Directly compared **3rd-class women** against **1st-class men** to show whether evacuation priority (`Sex`) outweighed ticket wealth (`Pclass`).

### 2. Code Walkthrough Table (Cell 13)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `df["Title_Group"] = df["Title_Raw"].map(title_granular_map).fillna("Other")` | Maps raw titles into 6 granular social groups separating Officers/Professionals from Royalty/Nobility. |
| `df.groupby(["Pclass", "Has_Cabin"])["Survived"].agg(...)` | Measures cabin impact *inside* each ticket class instead of mixing 1st and 3rd Class together. |
| `top10_cutoff = df["Fare_Per_Person"].quantile(0.90)` | Finds the exact 90th-percentile individual fare threshold defining the top 10% luxury payers. |
| `df.pivot_table(index="Embarked", columns="Pclass", values="Survived", ...)` | Builds the 3×3 matrix of survival rates and counts for the annotated heatmap. |
| `sns.heatmap(..., annot=q9_annot, fmt="", cmap="YlGnBu")` | Draws the 3×3 heatmap with custom two-line cell labels showing both `%` and `(n=count)`. |
| `save_chart(fig, "07_eda_q6_to_q10.png")` | Exports the Q9 heatmap and Q10 comparison bar chart at 300 DPI into `../charts/`. |

### 3. Cell 13 Interview Q&A Takeaways
- **Q1: Why is `Q9` (`Embarked × Pclass` heatmap) better than just looking at survival by `Embarked` alone?**
  - **Answer:** *"On its own, Cherbourg (C) looks 'safer' (`55%` survival), but that's a confounding effect—a much larger share of Cherbourg passengers bought 1st-Class tickets. Showing both `Embarked` and `Pclass` together in a 3×3 heatmap with sample counts `(n=...)` exposes the real driver behind the port difference."*
- **Q2: Why did you check `Has_Cabin` inside each `Pclass` in `Q7`?**
  - **Answer:** *"Almost all 1st-Class passengers had cabins, while very few 3rd-Class passengers did. Comparing cabin vs. no-cabin **inside the same class** prevents mixing up cabin access with ticket class."*

  ## Phase 3 (Expanded EDA Bank — Part 3): Questions Q11 to Q15 — Cell 14

### 1. What We Built & Why
- **Q11 (Shared Ticket Fate):** Checked all groups with `Ticket_Group_Size > 1` to see whether people traveling on the same ticket survived together, perished together, or had a split ("mixed") fate.
- **Q12 (Mothers vs. Fathers):** Isolated parents traveling with children (`Parch > 0` and `Age >= 18`) to compare survival rates between mothers and fathers.
- **Q13 (15 Zero-Fare Anomalies):** Used our Phase 1 `Is_Zero_Fare` flag to inspect the exact 15 passengers who originally had `Fare == $0` and their survival outcome.
- **Q14 (Skewness & Kurtosis):** Measured **skewness** (how much data leans to one side instead of forming a balanced bell curve) and **kurtosis** (how heavy the outlier tails are) for `Age` and `Fare_Per_Person` — mathematically justifying why Phase 4 must use non-parametric tests for fare.
- **Q15 (Multicollinearity Check):** Ranked numeric features by absolute correlation with `Survived` (`sort_values(key=abs, ascending=False)`) so we see the strongest signals without double-counting overlapping features (like `Pclass` vs. `Has_Cabin` / `Fare_Per_Person`).

### 2. Code Walkthrough Table (Cell 14)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `shared_tickets = df[df["Ticket_Group_Size"] > 1].groupby("Ticket")["Survived"].agg(...)` | Aggregates total passengers and total survivors for every shared ticket number. |
| `parents_df = df[(df["Parch"] > 0) & (df["Age"] >= 18)]` | Filters strictly to adult parents traveling with at least one child (`Parch > 0`). |
| `zero_fare_df = df[df["Is_Zero_Fare"] == 1][...]` | Pulls back the exact 15 flagged `$0` fare rows to inspect who they were and how many survived. |
| `df["Fare_Per_Person"].skew()` / `.kurt()` | Computes skewness (asymmetry) and kurtosis (tail heaviness) to check normality numerically. |
| `corr()["Survived"].drop("Survived").sort_values(key=abs, ascending=False)` | Ranks every numeric feature from strongest to weakest linear link with `Survived`. |
| `save_chart(fig, "08_eda_q11_to_q15.png")` | Exports the Q11 and Q12 visual panel at print-sharp 300 DPI into `../charts/`. |

### 3. Cell 14 Interview Q&A Takeaways
- **Q1: Why check skewness and kurtosis *before* running hypothesis tests?**
  - **Answer:** *"Because parametric tests like t-tests assume data follows a roughly normal bell curve. Checking skewness and kurtosis proves mathematically that `Fare_Per_Person` is heavily right-skewed with extreme tails—justifying our switch to the non-parametric Mann-Whitney U test in Phase 4."*
- **Q2: What does multicollinearity mean in Q15, and why does it matter?**
  - **Answer:** *"Multicollinearity happens when two input features carry overlapping information (like `Pclass` and `Has_Cabin`, or `Family_Size` and `Is_Alone`). Noting it early prevents double-counting the same underlying wealth or family signal later in modeling or storytelling."*

## Phase 4 Quick Reference: Hypothesis Testing in Simple English

### 1. Why Do We Run Hypothesis Testing?
A chart can *look* like one group survived more than another—but a skeptical reviewer (or interviewer) will ask: *"How do you know that wasn't just random luck?"* Hypothesis testing is the math that proves whether a pattern is **statistically real** or could easily happen by **pure chance**.

### 2. The Courtroom Analogy ($H_0$ vs. $H_1$)
- **$H_0$ (Null Hypothesis) = "Innocent until proven guilty."** Always assumes **nothing special is happening** (no real difference, no real link between variables).
- **$H_1$ (Alternative Hypothesis) = "The claim we are testing."** States that **there IS a real difference or link**.
- You never "prove" $H_0$ is 100% true—you either find enough evidence to **Reject $H_0$** (the pattern is real) or **Fail to Reject $H_0$** (not enough evidence; it could be random luck).

### 3. The Golden Rule ($\alpha$ and $p$-value)
- **Significance Level ($\alpha = 0.05$):** The bar you set *before* running the test. It means: *"I will only accept this pattern as real if there is less than a 5% chance it happened by luck."*
- **$p$-value (probability of chance):** The exact probability of seeing a gap this big (or bigger) **if $H_0$ were actually true**.

| Result | Decision | Plain-English Meaning |
| :--- | :--- | :--- |
| **`p < 0.05`** | **Reject $H_0$ ✅** | Statistically significant — the pattern is very unlikely to be random luck. |
| **`p >= 0.05`** | **Fail to Reject $H_0$** | Not enough proof — the gap could just be random sample noise. |

### 4. Which Statistical Test Do I Pick?
Choose the test based on the *type* of columns you are comparing:

| Data Comparison | Test to Use | Used in This Project |
| :--- | :--- | :--- |
| **Category vs. Category** (e.g., `Sex` or `Travel_Group` vs. `Survived`) | **Chi-Square Test ($\chi^2$)** | **H1, H3** |
| **Two Yes/No Percentages** (e.g., `Has_Cabin` = 1 vs. 0) | **Two-Proportion Z-Test** | **H4, H6** |
| **Skewed Number across 2 Groups** (non-normal distribution) | **Mann-Whitney U Test** | **H2** (after Shapiro-Wilk) |
| **Skewed Number across 3+ Groups** (non-normal distribution) | **Kruskal-Wallis H Test** | **H5** |

### 5. Why Check Effect Size (Cramér's V)?
A tiny $p$-value only tells you a gap is *real*, not how *big* it is. **Effect size** (like **Cramér's V** on a `0` to `1` scale in H1 and H3) tells you whether the difference is actually **strong enough to matter** in the real world.


  ## Phase 4 (Hypothesis Testing — Part 1): H1 & H2 — Cell 15

### 1. What We Built & Why
- **Formal Null ($H_0$) & Alternative ($H_1$) Statements:** Printed $H_0$ (assumes *no real difference/link*) and $H_1$ (what we test for) directly above each test before reporting the $p$-value (probability the pattern happened by random luck) at $\alpha = 0.05$.
- **H1 — Sex vs. Survival Inside Every `Pclass` (Chi-Square + Cramér's V):** Tested whether gender still mattered *within* 1st, 2nd, and 3rd Class separately, and calculated **Cramér's V** (a `0` to `1` score measuring how *strong* the link is, not just whether a $p$-value is small).
- **H2 — `Fare_Per_Person` vs. Survival (Shapiro-Wilk → Mann-Whitney U):**
  1. Ran **Shapiro-Wilk** first to prove mathematically that `Fare_Per_Person` is non-normal (heavily skewed).
  2. Used the non-parametric **Mann-Whitney U test** (compares ranks instead of assuming a bell curve) to test whether survivors paid higher individual fares than non-survivors.

### 2. Code Walkthrough Table (Cell 15)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `alpha = 0.05` | Sets the standard 5% cutoff (if $p < 0.05$, we reject $H_0$). |
| `chi2, p_val, dof, _ = chi2_contingency(ct)` | Runs the Chi-Square test of independence inside each ticket class separately. |
| `cramers_v = np.sqrt(chi2 / (n * min_dim))` | Computes Cramér's V (effect size) to measure how strongly `Sex` and `Survived` are linked. |
| `sw_stat_s, sw_p_s = shapiro(fare_surv)` | Checks whether `Fare_Per_Person` follows a normal bell curve before choosing the comparison test. |
| `u_stat, p_fare = mannwhitneyu(fare_surv, fare_died, alternative="two-sided")` | Runs the non-parametric rank test comparing individual fares of survivors vs. non-survivors. |

### 3. Cell 15 Interview Q&A Takeaways
- **Q1: Why add Cramér's V on top of the Chi-Square $p$-value?**
  - **Answer:** *"A $p$-value only tells you whether a relationship is likely real, not how big it is. With large datasets, tiny differences can look statistically significant. Cramér's V measures the actual strength of the association on a 0–1 scale."*
- **Q2: Why run Shapiro-Wilk *before* Mann-Whitney U in H2?**
  - **Answer:** *"Shapiro-Wilk tests normality. Proving that `Fare_Per_Person` fails normality (`p < 0.05`) justifies why we used the non-parametric Mann-Whitney U test instead of a standard t-test."*


  ## Phase 4 (Hypothesis Testing — Part 2): H3 & H4 — Cell 16

### 1. What We Built & Why
- **H3 — `Travel_Group` vs. Survival (Chi-Square Test):** Tested whether the inverted-U pattern we saw in Cell 12 (`Solo`, `Small Family 2-4`, `Large Family 5+`) is a statistically real effect or random noise. Added **Cramér's V** (effect size from `0` to `1`) to measure the strength of the relationship.
- **H4 — `Has_Cabin` Inside 1st Class Only (Two-Proportion Z-Test):** Filtered strictly to **1st Class** (`df["Pclass"] == 1`) before comparing survival percentages for `Has_Cabin = 1` vs. `Has_Cabin = 0`. Controlling for class answers whether having a recorded cabin actually boosted survival *beyond* just being rich enough to afford 1st Class.

### 2. Code Walkthrough Table (Cell 16)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `ct_h3 = pd.crosstab(df["Travel_Group"], df["Survived"])` | Builds a 3×2 contingency table counting survivors and non-survivors in each travel group. |
| `chi2_h3, p_h3, dof_h3, _ = chi2_contingency(ct_h3)` | Runs the Chi-Square test across the 3 family group categories. |
| `cramers_v_h3 = np.sqrt(chi2_h3 / (n_h3 * (min(ct_h3.shape) - 1)))` | Measures how strongly `Travel_Group` is linked to survival on a 0–1 scale. |
| `p1_df = df[df["Pclass"] == 1]` | Isolates 1st Class passengers only so ticket class does not confound the cabin test. |
| `z_h4, p_h4 = proportions_ztest(count=..., nobs=...)` | Compares the exact survival proportions of cabin holders vs. non-cabin holders inside 1st Class. |

### 3. Cell 16 Interview Q&A Takeaways
- **Q1: Why filter to `Pclass == 1` before testing `Has_Cabin` in H4?**
  - **Answer:** *"Because in the full dataset, cabin holders are mostly 1st Class while non-cabin holders are mostly 3rd Class. Filtering to 1st Class alone controls for class so we test the true independent effect of having a recorded cabin."*
- **Q2: Why use a Two-Proportion Z-Test in H4 instead of a Chi-Square test?**
  - **Answer:** *"When comparing two exact yes/no percentages (like survival rate of Cabin vs. No Cabin), a Two-Proportion Z-Test directly measures the difference between those two proportions and is clean and easy to interpret alongside group survival percentages."*

  ## Phase 4 (Hypothesis Testing — Part 3): H5 & H6 — Cell 17

### 1. What We Built & Why
- **H5 — `Age` Across 1st, 2nd, and 3rd Class (Kruskal-Wallis H Test):** Compared continuous passenger `Age` across **three independent ticket classes** at once. Because `Age` has mild skew and outliers, the **Kruskal-Wallis H test** (non-parametric alternative to ANOVA—compares ranks across 3+ groups) gives a reliable $p$-value without assuming a perfect bell curve.
- **H6 — Shared vs. Solo Ticket Holders (Two-Proportion Z-Test):** Directly tested whether passengers traveling on a **shared ticket (`Ticket_Group_Size > 1`)** survived at a different percentage than **solo ticket holders (`Ticket_Group_Size == 1`)**.

### 2. Code Walkthrough Table (Cell 17)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `h_stat, p_h5 = kruskal(age_p1, age_p2, age_p3)` | Runs the Kruskal-Wallis H test across 3 independent class age groups at once. |
| `age_p1.median()` / `age_p2.median()` / `age_p3.median()` | Prints the exact median age per class so the direction of the gap is clear immediately. |
| `shared_df = df[df["Ticket_Group_Size"] > 1]` | Isolates passengers sharing a ticket number with at least one other person. |
| `z_h6, p_h6 = proportions_ztest(count=..., nobs=...)` | Compares the exact survival percentages of shared-ticket vs. solo-ticket passengers. |

### 3. Cell 17 Interview Q&A Takeaways
- **Q1: Why use Kruskal-Wallis H in H5 instead of a Mann-Whitney U test?**
  - **Answer:** *"Mann-Whitney U only compares **two** groups (like survivors vs. non-survivors in H2). When comparing a skewed numeric variable across **three or more** independent groups (`Pclass` 1, 2, and 3), Kruskal-Wallis H is the right non-parametric test."*
- **Q2: Why did you test `Ticket_Group_Size > 1` vs. `== 1` in H6 when you already tested `Travel_Group` in H3?**
  - **Answer:** *"`Travel_Group` comes from family columns (`SibSp + Parch + 1`), whereas `Ticket_Group_Size` captures **everyone** sharing a booking—including nannies, friends, or companions who weren't blood relatives. Testing both proves the group-survival advantage holds across both definitions."*


  ## Phase 4 (Conclusion & Export): Q1–Q15 Summary, H1–H6 Scorecard & Master CSV — Cell 18

### 1. What We Built & Why
- **Complete Q1–Q15 EDA Summary Table (`q_summary_df`):** Pulled the exact dynamic metrics from Phases 2–3 into one unified table so reviewers and interviewers can scan all 15 research answers in one place without scrolling through earlier cells.
- **Unified Hypothesis Scorecard (`final_scorecard`):** Summarized all 6 formal statistical tests (`H1`–`H6`) alongside their test methods, $p$-values, and decisions at $\alpha = 0.05$.
- **Final Enriched CSV Export (`titanic_cleaned.csv`):** Overwrote the Phase 1 clean file with the **complete engineered dataset** (including `Fare_Per_Person`, `Ticket_Group_Size`, `Title`, `Title_Group`, `Age_Group`, `Travel_Group`, `Family_Size`, `Is_Alone`, `Has_Cabin`, `Deck`, and `Is_Zero_Fare`) so the Phase 5 Streamlit dashboard (`app.py`) reads every feature from one clean source of truth.

### 2. Code Walkthrough Table (Cell 18)
| Code Line | One-Line Explanation |
| :--- | :--- |
| `q_summary_df = pd.DataFrame(q_summary, ...)` | Combines the exact findings for all 15 EDA questions (`Q1`–`Q15`) dynamically from earlier cells. |
| `final_scorecard = pd.DataFrame([...])` | Combines all 6 hypothesis tests (`H1`–`H6`), statistical methods, $p$-values, and decisions into one table. |
| `df.to_csv(FINAL_DATA_PATH, index=False)` | Exports the final enriched dataset with all engineered columns and zero missing values for `app.py`. |
| `df.isnull().sum().sum()` | Final sanity check confirming zero `NaN` values exist anywhere in the exported file. |

### 3. Cell 18 Interview Q&A Takeaways
- **Q1: Why export a single updated `titanic_cleaned.csv` at the very end of the notebook instead of re-cleaning inside `app.py`?**
  - **Answer:** *"Re-cleaning inside the dashboard slows down load times and risks mismatches between notebook numbers and web app numbers. Exporting one locked, enriched CSV at the end of the notebook creates a single source of truth for Streamlit."*
- **Q2: If you had to summarize the entire Titanic investigation in 30 seconds for a non-technical stakeholder, what would you say?**
  - **Answer:** *"Overall survival was 38.4%, and evacuation priority beat wealth: females survived at over 3× the rate of males, and even 3rd-class women survived more often than 1st-class men. Ticket class and cabin access mattered heavily, while traveling in a small family (2–4) outperformed both solo travelers and large families (5+)."*


  ---

## Phase 5: Interactive Streamlit Dashboard — `app.py`

### 1. What We Built & Why
- **Live Portfolio Web App (`app.py`):** Turned the static notebook findings into a fast, interactive 4-tab web dashboard styled with `.streamlit/config.toml` and `theme_utils.py` (obsidian `#0E1117` dark theme + `#00D4FF` cyan accents).
- **Single Source of Truth:** Reads directly from the enriched `data/titanic_cleaned.csv` exported in Cell 18 so dashboard numbers always match the notebook and PDF report.
- **Variety in Sidebar Controls:** Used 4 distinct widget types (`st.segmented_control`, `st.pills`, `st.slider`, `st.multiselect`) across 5 filters instead of repeating plain dropdowns.
- **Interpretable Baseline Predictor (Tab 4):** Used a lightweight `LogisticRegression` model from `scikit-learn` (built directly on log-odds and probability) so visitors can test *what-if* passenger profiles and see exactly which features pushed the estimate up or down.

---

### 2. Streamlit Code Walkthrough Table (New Functions Only — No Repeated Imports)
| Streamlit Code / Pattern | Plain-English Explanation |
| :--- | :--- |
| `st.set_page_config(layout="wide", ...)` | Configures page title, icon, and full-width layout. **Must always be the very first Streamlit command** in `app.py`. |
| `@st.cache_data` (on `load_data()`) | Remembers the loaded CSV in memory so Streamlit doesn't re-read the file from disk every time a user clicks a filter. |
| `@st.cache_resource` (on `train_logistic_baseline()`) | Caches the trained ML model and scaler once per app session so sliders in Tab 4 respond instantly without retraining. |
| `st.stop()` | Halts execution cleanly right there (e.g., if the CSV is missing, filters return 0 rows, or a Tab 4 pill is unselected) instead of crashing with a red traceback. |
| `st.segmented_control("Gender", ["All", "Female", "Male"])` | Modern joined toggle button bar (single-select by default). |
| `st.pills("Passenger Class", ..., selection_mode="multi")` | Clickable rounded pill tags. In `selection_mode="single"` (used in Tab 4), clicking an active pill unselects it and returns `None`. |
| `st.slider("Age Range", min, max, (min, max))` | Dual-thumb range slider when given a tuple default `(min, max)`; single-thumb slider when given one number. |
| `st.columns(3)` / `st.columns([1, 1.3])` | Splits the screen horizontally into side-by-side panels (equal widths with an integer, custom ratio with a list). |
| `col.metric(label, value, delta)` | Renders the styled dark KPI cards with a big cyan headline number and small subtitle delta. |
| `st.download_button(data=..., file_name=..., mime="text/csv")` | Lets visitors download the currently filtered cleaned dataset directly from the browser. |
| `st.tabs([...])` | Creates top-level tabs and **nested sub-tabs** (used inside Tab 2 to keep Q1–Q15 clean and organized). |
| `st.expander("...")` | Creates a collapsible accordion dropdown—ideal for hiding detailed tables, column guides, or H1–H6 breakdowns until clicked. |
| `st.plotly_chart(fig, use_container_width=True)` | Embeds an interactive Plotly chart that automatically stretches to fit its column width. |
| `key="sim_sex"` (unique widget `key`) | Gives a widget a unique ID so Streamlit doesn't confuse it with another widget that has similar labels (e.g., sidebar `Sex` vs. Tab 4 `sim_sex`). |

---

### 3. `app.py` Interview Q&A Takeaways
- **Q1: Why did you use `@st.cache_data` for the CSV and `@st.cache_resource` for the Logistic Regression model?**
  - **Answer:** *"`@st.cache_data` is for serializable data objects like DataFrames and CSVs, while `@st.cache_resource` is for shared heavy objects like trained ML models and scalers. Caching both keeps the dashboard fast and prevents re-reading the file or retraining the model on every filter click."*
- **Q2: Why is Logistic Regression a good fit for Tab 4 even before diving deep into advanced ML?**
  - **Answer:** *"Logistic Regression is built directly on probability and log-odds—the exact foundation used in our Q1 odds ratio analysis. It's completely transparent, so we can plot each feature's exact push toward survival or risk instead of showing a black-box prediction."*
- **Q3: Why did changing Age, Fare, or Cabin barely move the probability for a 1st-Class Female in Tab 4?**
  - **Answer:** *"Because Logistic Regression uses an S-shaped sigmoid curve. A 1st-Class Female already sits near the flat top of the curve (~94%+), so secondary features only nudge the estimate slightly. In contrast, switching to 2nd Class or Male puts the passenger in the steeper middle of the curve where Age, Fare, and Family Size create much larger swings."*
- **Q4: How do you prevent your dashboard from crashing when users pick unusual filter combinations?**
  - **Answer:** *"By adding defensive guards—checking `if len(df) == 0:` after filtering, handling `None` returns from deselected pills/segmented controls, and using `st.warning()` + `st.stop()` so visitors see a clear message instead of a Python traceback."*

---


### 4. Useful Tips & Common Error Guards (Notebook + Streamlit)
| Common Error / Issue | Why It Happens | Safe Fix / Best Practice |
| :--- | :--- | :--- |
| **`KeyError: None`** *(e.g., Tab 4 `sim_pclass`)* | In `st.pills` or `st.segmented_control`, clicking the active button deselects it and returns `None`. Looking up `dict[None]` crashes Python. | Always check `if sim_pclass is None:` (show warning + `st.stop()`) or use `.get(sim_pclass, default_value)` instead of `[sim_pclass]`. |
| **`StreamlitAPIException: Duplicate Widget ID`** | Two widgets have the exact same label and type (e.g., two `"Gender"` toggles—one in sidebar, one in Tab 4). | Always pass a unique `key="..."` parameter to widgets that might repeat across tabs. |
| **`set_page_config() must be first`** | Any `st.title()`, `st.write()`, or even a cached function that writes a warning ran before `st.set_page_config()`. | Keep `st.set_page_config()` at the very top, right after imports. |
| **`ZeroDivisionError` / Empty Group (`N/A`)** | Aggressive sidebar filtering leaves `0` females, `0` males, or `0` children in the current slice. | Check `if len(sub) > 0:` before computing `.mean()`, and show `"N/A"` or `st.info(...)` when a subgroup is empty. |
| **`FileNotFoundError` on Deployment** | Hardcoded Windows paths (like `B:\...\data\titanic_cleaned.csv`) don't exist on Streamlit Community Cloud (Linux). | Always use relative paths via `os.path.join("data", "titanic_cleaned.csv")` with a fallback list inside `load_data()`. |
| **Dark-Mode Chart Text Disappearing** | Plotly defaults can turn tick labels or titles faint on dark backgrounds. | Pass every Plotly figure through `style_plotly_dark(fig, x_title, y_title)` from `theme_utils.py`. |
| **Before Pushing to GitHub (`README.md` later)** | Live Streamlit Cloud needs exact package versions and relative file paths to deploy smoothly. | Confirm `requirements.txt` includes `streamlit`, `pandas`, `numpy`, `plotly`, `scipy`, `statsmodels`, `scikit-learn`. Add the live Streamlit URL to `README.md` right after deployment. |

---

## Phase 6: Deployment Phase — Streamlit Community Cloud & Git Sync

### 1. What We Built & Why
- **Live Cloud Deployment (`titanic-survival-investigation`):** Deployed the 4-tab Streamlit dashboard (`app.py`) from the `titanic-survival-investigation/` subfolder inside the master `Data-Analytics-Portfolio` GitHub repository to Streamlit Community Cloud.
- **Naming Convention Locked:** Matched the live app URL slug to the exact GitHub project folder name in all lowercase with hyphens (`titanic-survival-investigation`).
- **Production Fixes Resolved:** Fixed three real-world cloud deployment issues—missing `scikit-learn` dependency, subfolder file-path resolution (`FileNotFoundError`), and a rejected `git push` due to remote commits on GitHub.

---

### 2. Deployment & Git Troubleshooting Walkthrough Table
| Step / Issue Fixed | Command or Code Used | Plain-English Explanation |
| :--- | :--- | :--- |
| **`ModuleNotFoundError: sklearn`** | Added `scikit-learn` to `requirements.txt` | Streamlit Cloud only installs libraries listed in `requirements.txt` (even if they already exist in your local `venv`). |
| **`FileNotFoundError` (`titanic_cleaned.csv`)** | `base_dir = os.path.dirname(os.path.abspath(__file__))` | Because `app.py` sits inside a subfolder, Streamlit Cloud runs from the repo root. Using `__file__` forces Python to look right next to `app.py` on both Windows and Linux. |
| **Stale App Cache on Cloud** | **Manage app → `⋮` → Reboot app** | Forces Streamlit Community Cloud to reload the latest pushed `app.py` and re-run cleanly after a GitHub update. |
| **`git push` Rejected (`fetch first`)** | `git pull --rebase origin main` then `git push origin main` | Downloads newer remote commits from GitHub (e.g., edits made in the browser), neatly places local commits on top, and pushes cleanly without overwriting work. |

---

### 3. Phase 6 Interview Q&A Takeaways
- **Q1: Why did your Streamlit app find `titanic_cleaned.csv` locally on Windows but fail with `FileNotFoundError` on Streamlit Cloud?**
  - **Answer:** *"On my laptop, I ran Streamlit from inside the project folder, so a relative path like `data/titanic_cleaned.csv` worked. On Streamlit Cloud, the app ran from the root of my master portfolio repo. Anchoring the path with `os.path.dirname(os.path.abspath(__file__))` guarantees the app always finds its CSV regardless of where the server starts."*
- **Q2: What do you do if `git push` fails with `rejected (fetch first)`?**
  - **Answer:** *"It means GitHub has a newer commit that my local machine doesn't have yet. I run `git pull --rebase origin main` to sync the remote changes and replay my local commit cleanly on top, then run `git push origin main`."*

  