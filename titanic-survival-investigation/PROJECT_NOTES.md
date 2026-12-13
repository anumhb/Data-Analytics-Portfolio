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

### 2. Step 0 Terminal Commands Walkthrough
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



## Step 0.5: Modular Dark-Theme Architecture (`.streamlit/config.toml` & `theme_utils.py`)

### 1. What We Built & Why
* **Problem Solved:** When a user's Windows or web browser is set to Light Mode, Streamlit's default theme engine overrides custom CSS and turns dropdown menus, clear-all (`x`) buttons, and chart backgrounds bright white—making text invisible.
* **Two-Layer Solution:**
  1. **`.streamlit/config.toml` (Configuration File):** A built-in Streamlit settings file using TOML (Tom's Obvious Minimal Language—a simple key-value configuration format) that locks Streamlit's core React theme engine to `base = "dark"` across local machines and Streamlit Community Cloud.
  2. **`theme_utils.py` (Reusable Helper Module):** A standalone Python utility file containing `apply_dark_theme()` (custom CSS for KPI cards, active cyan tabs, and buttons) and `style_plotly_dark(fig)` (forces visible gridlines and bright axis labels on Plotly charts). Separating styling into `theme_utils.py` keeps the main `app.py` clean and makes the theme reusable across future portfolio projects.

### 2. Code & Configuration Walkthrough Table
| File & Code Line | One-Line Plain-English Explanation |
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

  