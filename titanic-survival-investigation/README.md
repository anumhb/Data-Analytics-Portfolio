# Titanic Survival & Socio-Behavioral Investigation

[![Live Streamlit App](https://img.shields.io/badge/Streamlit-Live%20Dashboard-00D4FF?style=for-the-badge&logo=streamlit&logoColor=white)](https://titanic-survival-investigation.streamlit.app/)
[![GitHub Folder](https://img.shields.io/badge/GitHub-Project%20Folder-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/anumhb/Data-Analytics-Portfolio/tree/main/titanic-survival-investigation)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)

An end-to-end data analytics investigation of **891 Titanic passenger records**, combining rigorous data cleaning with automated QA checks, **15 structured EDA questions (`Q1–Q15`)**, **6 formal hypothesis tests (`H1–H6` at α = 0.05)**, a **5-page PDF report**, and a **4-tab interactive Streamlit dashboard**.

---

## Live Demo & Deliverables

* **Interactive Web Dashboard:** [titanic-survival-investigation.streamlit.app](https://titanic-survival-investigation.streamlit.app/)
* **GitHub Repository Folder:** [Data-Analytics-Portfolio/titanic-survival-investigation](https://github.com/anumhb/Data-Analytics-Portfolio/tree/main/titanic-survival-investigation)
* **Formal PDF Report:** `Titanic Survival & Socio-Behavioral Investigation Report.pdf`
* **Analysis Notebook:** `notebooks/titanic_deep_eda_hypothesis.ipynb`
* **Study & Architecture Notes:** `PROJECT_NOTES.md`

---

## Key Highlights & Findings

* **Overall Survival Baseline:** **38.38%** (342 survived, 549 perished) across 891 passengers.
* **Evacuation Priority Beat Wealth (`Q1`, `Q10`, `H1`):** Female passengers survived at **74.2%** compared to **18.9%** for males—and 3rd-class women survived more often than 1st-class men.
* **Shared-Ticket Anomaly Fixed (`Q4`, `H2`):** Audit uncovered **344 passengers sharing tickets** (`681` unique tickets across `891` rows). Engineering `Fare_Per_Person` prevented overstating individual ticket wealth, and Mann-Whitney U confirmed survivors paid significantly higher individual fares.
* **Hidden `$0` Fares Handled (`Q13`):** Flagged and median-imputed **15 `$0.00` fare records** using class medians calculated strictly from paying passengers (`Fare > 0`).
* **Inverted-U Family Curve (`Q5`, `H3`):** Small families (`2–4`) survived significantly more often than both solo travelers (`1`) and large families (`5+`).
* **Cabin Access & Class Confounding (`Q7`, `Q9`, `H4`):** Controlling for `Pclass` isolated cabin impact inside 1st Class, while the `3×3 Embarked × Pclass` heatmap proved Cherbourg's higher survival rate was driven by its larger share of 1st-class passengers.

---

## Expanded EDA Bank (`Q1–Q15` Overview)

| ID | Research Question | Focus / Key Takeaway |
| :--- | :--- | :--- |
| **Q1** | Gender Odds Ratio | Measured how many times higher female survival odds were compared to males (`74.2%` vs. `18.9%`). |
| **Q2** | Class Hierarchy | Mapped exact counts and survival rates across 1st (`63.0%`), 2nd (`47.3%`), and 3rd Class (`24.2%`). |
| **Q3** | Children Priority by Class | Tested whether "women and children first" held equally; 3rd-class children lagged behind 1st & 2nd Class. |
| **Q4** | True Individual Fare | Compared raw ticket totals vs. engineered `Fare_Per_Person` across survivors and non-survivors. |
| **Q5** | Inverted-U Family Curve | Confirmed small families (`2–4`) outperformed both solo travelers (`1`) and large families (`5+`). |
| **Q6** | Granular Titles (`Title_Group`) | Separated rare titles into *Officer/Professional* vs. *Royalty/Nobility* to check status vs. duty. |
| **Q7** | `Has_Cabin` Inside Each Class | Controlled for `Pclass` to test cabin access within the same ticket class. |
| **Q8** | Top-Decile Luxury Exceptions | Audited the top 10% highest `Fare_Per_Person` payers who still perished. |
| **Q9** | `3×3 Embarked × Pclass` Heatmap | Proved Cherbourg's higher survival (`55.4%`) was driven by its larger share of 1st-class passengers. |
| **Q10** | Gender vs. Wealth Showdown | Directly compared 3rd-class women against 1st-class men to show evacuation priority beat wealth. |
| **Q11** | Shared Ticket Fate | Classified shared bookings (`Ticket_Group_Size > 1`) into *All Survived*, *All Perished*, or *Mixed*. |
| **Q12** | Mothers vs. Fathers | Compared survival rates of adult parents traveling with children (`Parch > 0`, `Age ≥ 18`). |
| **Q13** | 15 Zero-Fare Anomalies | Audited the 15 flagged `Is_Zero_Fare` records and their survival outcomes. |
| **Q14** | Skewness & Kurtosis | Proved `Fare_Per_Person` is non-normal, justifying non-parametric tests (Mann-Whitney U) in Phase 4. |
| **Q15** | Multicollinearity Check | Ranked absolute correlations with `Survived` to flag overlapping wealth/family signals (`Pclass`, `Has_Cabin`, `Fare_Per_Person`). |

---

## Hypothesis Testing Summary (α = 0.05)

| ID | Research Question | Statistical Test |
| :--- | :--- | :--- |
| **H1** | Sex vs. Survival inside each `Pclass` | Chi-Square ($\chi^2$) + Cramér's V |
| **H2** | `Fare_Per_Person` vs. Survival | Shapiro-Wilk → Mann-Whitney U |
| **H3** | `Travel_Group` vs. Survival | Chi-Square ($\chi^2$) + Cramér's V |
| **H4** | `Has_Cabin` inside 1st Class only | Two-Proportion Z-Test |
| **H5** | `Age` across `Pclass` 1, 2, and 3 | Kruskal-Wallis H Test |
| **H6** | Shared vs. Solo ticket holders | Two-Proportion Z-Test |

---

## Dashboard Features (`app.py`)

* **4-Tab Layout:** *Executive Overview*, *Deep Visual EDA (`Q1–Q15`)*, *Hypothesis Testing Lab (`H1–H6`)*, and *What-If Survival Explorer*.
* **Interactive Sidebar Controls:** 5 cohort filters built with 4 distinct widget types (`st.segmented_control`, `st.pills`, `st.slider`, `st.multiselect`) plus filtered CSV download.
* **Transparent Baseline Predictor:** Lightweight `LogisticRegression` model (`scikit-learn`) showing exact feature impact bars for any custom passenger profile.
* **Custom Dark Theme:** Engine-locked Obsidian & Electric Cyan palette via `.streamlit/config.toml` and reusable `theme_utils.py`.

---

## Project Structure

```text
titanic-survival-investigation/
├── .streamlit/
│   └── config.toml                                             # Engine-locked dark theme config
├── charts/                                                     # 300 DPI publication-ready PNG visuals (01–08 + flowchart)
├── data/
│   ├── Titanic.csv                                             # Original raw dataset (891 × 12)
│   └── titanic_cleaned.csv                                     # Enriched cleaned dataset (single source of truth)
├── notebooks/
│   └── titanic_deep_eda_hypothesis.ipynb                       # Phases 1–4 notebook (Audit, Cleaning, Q1–Q15, H1–H6)
├── app.py                                                      # 4-tab interactive Streamlit dashboard
├── theme_utils.py                                              # Reusable CSS & Plotly dark-theme helpers
├── requirements.txt                                            # Exact Python dependencies for reproducibility
├── PROJECT_NOTES.md                                            # Cell-by-cell walkthrough, error guards & interview Q&A
├── Titanic Survival & Socio-Behavioral Investigation Report.pdf # Formal 5-page EDA & hypothesis report
└── README.md