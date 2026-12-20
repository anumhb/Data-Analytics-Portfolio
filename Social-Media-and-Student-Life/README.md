# Student Social Media Impact on Life & Academic Performance

An end-to-end Exploratory Data Analysis (EDA) and interactive **Streamlit** dashboard examining how daily social media habits affect student sleep, perceived stress, and academic performance (GPA).

## 📌 Project Overview

This project analyzes a survey dataset of **4,500 students** (`Social_media_impact_on_life.csv`) across 16 attributes—including academic level, primary social media platform, daily usage hours, late-night usage, sleep duration, stress score, and GPA.

* **Interactive Dashboard (`app.py`)**: A dark-themed Streamlit web app with dynamic sidebar filters, interactive Plotly/Matplotlib/Seaborn visualizations, and CSV export support.

* **EDA Notebook**: A Google Colab/Jupyter notebook covering data quality checks, missing value inspection, IQR outlier detection, univariate analysis, and bivariate correlation analysis.

## 📊 Key Dataset Highlights

| Metric | Value | 
| ----- | ----- | 
| **Total Records** | 4,500 students | 
| **Total Features** | 16 columns | 
| **Average Age** | 18.7 years (Range: 15–26) | 
| **Avg. Daily Usage** | 5.30 hours | 
| **Avg. Sleep Duration** | 6.70 hours | 
| **Avg. GPA** | 3.43 | 
| **Missing Values** | `Perceived_Stress_Score` (46), `Academic_Performance_GPA` (85) | 

## ✨ Dashboard Features (`app.py`)

### Sidebar Filters

* **Academic Level**

* **Primary Platform**

* **Daily Usage Hours** (range slider)

* **Late-Night Usage**

* **Reset Filters** button

### 5 Analytical Tabs

1. **Overview & Data**: High-level KPIs, data preview, and filtered CSV download.

2. **Impact & Platforms**: Breakdown of primary platforms and their reported impact.

3. **Usage vs. Sleep, Stress & GPA**: Interactive scatter plots with trendlines.

4. **Group & Impact Comparisons**: Boxplots and comparative charts across student groups.

5. **Findings & Conclusion**: Key takeaways from the analysis.

## 🛠️ Tech Stack

* **Python 3.x**

* **Streamlit** (Web dashboard)

* **Pandas & NumPy** (Data manipulation)

* **Plotly, Matplotlib & Seaborn** (Data visualization)

## 🚀 Getting Started

### 1. Clone the repository

```
git clone <your-repo-url>
cd <your-project-folder>

```

### 2. Install dependencies

```
pip install -r requirements.txt

```

### 3. Add the dataset

Make sure `Social_media_impact_on_life.csv` is placed in the same directory as `app.py`.

### 4. Run the Streamlit app

```
streamlit run app.py

```

## 📁 Project Structure

```
├── app.py                            # Streamlit interactive dashboard
├── requirements.txt                  # Python dependencies
├── README.md                         # Project documentation
├── Social_media_impact_on_life.csv   # Dataset (required to run locally)
└── *.ipynb                           # Exploratory Data Analysis (EDA) notebook

```

## 📝 License

This project is intended for educational and analytical purposes.