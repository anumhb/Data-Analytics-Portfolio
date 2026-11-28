# Core libraries for path handling, numerical operations, and tabular analysis
from pathlib import Path
import numpy as np
import pandas as pd

# Visualization libraries for dark-themed static and interactive Plotly charts
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go

# Streamlit for interactive web dashboard layout, caching, and filters
import streamlit as st

# Dark-theme palette: deep slate/charcoal surfaces, crisp light text, and subtle gridlines
BG_COLOR = "#0B1120"
PANEL_COLOR = "#111827"
CARD_SURFACE = "#1E293B"
TEXT_COLOR = "#F8FAFC"
MUTED_TEXT = "#94A3B8"
GRID_DARK_GRAY = "#283548"
ACCENT_PRIMARY = "#38BDF8"
ACCENT_SECONDARY = "#F59E0B"
IMPACT_PALETTE = {
    "Beneficial": "#22C55E",
    "Neutral": "#38BDF8",
    "Negative": "#EF4444",
}

# Configure wide layout and keep sidebar open
st.set_page_config(
    page_title="Student Social Media Impact on Life and Academic Performance",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Self-contained dark-theme CSS (no .streamlit/config.toml required)
st.markdown(
    f"""
   <style>
        /* Main app background and high-contrast light text */
        .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stHeader"],
        .main {{
            background-color: {BG_COLOR} !important;
            color: {TEXT_COLOR} !important;
        }}

        /* General text, captions, and checkboxes */
        .stApp p,
        .stApp span,
        .stApp label,
        .stApp li,
        [data-testid="stMarkdownContainer"],
        [data-testid="stCaptionContainer"],
        [data-testid="stCheckbox"] label span {{
            color: {TEXT_COLOR} !important;
        }}

        /* Checkbox checked state (red -> sky blue) */
        div[data-testid="stCheckbox"] input[type="checkbox"]:checked,
        div[data-testid="stCheckbox"] [aria-checked="true"] {{
            background-color: {ACCENT_PRIMARY} !important;
            border-color: {ACCENT_PRIMARY} !important;
        }}

        /* Theme headings */
        .stApp h1 {{
            color: {ACCENT_PRIMARY} !important;
            font-weight: 800 !important;
        }}
        .stApp h2,
        .stApp h3 {{
            color: {TEXT_COLOR} !important;
            border-left: 4px solid {ACCENT_SECONDARY};
            padding-left: 0.6rem;
        }}

        /* Sidebar dark panel and labels */
        section[data-testid="stSidebar"],
        section[data-testid="stSidebar"] > div {{
            background-color: {PANEL_COLOR} !important;
            border-right: 1px solid {GRID_DARK_GRAY} !important;
        }}
        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {{
            color: {ACCENT_PRIMARY} !important;
            border-left: none !important;
            padding-left: 0 !important;
        }}
        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] span,
        section[data-testid="stSidebar"] div {{
            color: {TEXT_COLOR} !important;
        }}

        /* Multiselect box, tags, and clean remove ('x') icon */
        section[data-testid="stSidebar"] div[data-baseweb="select"] > div {{
            background-color: {CARD_SURFACE} !important;
            color: {TEXT_COLOR} !important;
            border: 1px solid #475569 !important;
        }}
        section[data-testid="stSidebar"] span[data-baseweb="tag"] {{
            background-color: #273549 !important;
            color: {TEXT_COLOR} !important;
            border: 1px solid #475569 !important;
            border-radius: 6px !important;
            padding: 2px 8px !important;
        }}
        section[data-testid="stSidebar"] span[data-baseweb="tag"] span {{
            color: {TEXT_COLOR} !important;
            background: transparent !important;
        }}
        section[data-testid="stSidebar"] span[data-baseweb="tag"] > span:last-child,
        section[data-testid="stSidebar"] span[data-baseweb="tag"] [role="button"],
        section[data-testid="stSidebar"] span[data-baseweb="tag"] button,
        section[data-testid="stSidebar"] span[data-baseweb="tag"] div {{
            background: transparent !important;
            background-color: transparent !important;
            border: none !important;
            outline: none !important;
            box-shadow: none !important;
            padding: 0 0 0 6px !important;
            margin: 0 !important;
            display: inline-flex !important;
            align-items: center !important;
        }}
        section[data-testid="stSidebar"] span[data-baseweb="tag"] svg {{
            display: inline-block !important;
            color: {MUTED_TEXT} !important;
            fill: {MUTED_TEXT} !important;
            background: transparent !important;
            width: 14px !important;
            height: 14px !important;
        }}
        section[data-testid="stSidebar"] span[data-baseweb="tag"] svg:hover {{
            color: #F87171 !important;
            fill: #F87171 !important;
        }}
        section[data-testid="stSidebar"] div[data-baseweb="select"] > div > div:last-child svg {{
            color: {TEXT_COLOR} !important;
            fill: {TEXT_COLOR} !important;
        }}

        /* Slider and radio accent colors */
        div[data-testid="stSlider"] [data-testid="stThumbValue"],
        div[data-testid="stSlider"] div[data-testid="stTickBarMin"],
        div[data-testid="stSlider"] div[data-testid="stTickBarMax"] {{
            color: {ACCENT_SECONDARY} !important;
            font-weight: 700 !important;
        }}
        div[data-testid="stSlider"] [role="slider"] {{
            background-color: {ACCENT_PRIMARY} !important;
            border-color: {TEXT_COLOR} !important;
        }}
        div[data-testid="stRadio"] label[data-checked="true"] > div:first-child {{
            background-color: {ACCENT_PRIMARY} !important;
            border-color: {ACCENT_PRIMARY} !important;
        }}

        /* Simple box-free buttons across the app */
        button[kind="secondary"],
        button[kind="primary"],
        [data-testid="stBaseButton-secondary"],
        [data-testid="stBaseButton-primary"],
        [data-testid="stDownloadButton"] button {{
            background: transparent !important;
            background-color: transparent !important;
            border: none !important;
            border-radius: 0 !important;
            box-shadow: none !important;
            outline: none !important;
            padding: 0.25rem 0.1rem !important;
            color: {ACCENT_PRIMARY} !important;
            font-weight: 600 !important;
            text-decoration: underline !important;
            text-underline-offset: 3px !important;
            width: auto !important;
            min-height: 0 !important;
        }}
        button[kind="secondary"]:hover,
        button[kind="primary"]:hover,
        [data-testid="stBaseButton-secondary"]:hover,
        [data-testid="stBaseButton-primary"]:hover,
        [data-testid="stDownloadButton"] button:hover {{
            background: transparent !important;
            background-color: transparent !important;
            border: none !important;
            box-shadow: none !important;
            color: {ACCENT_SECONDARY} !important;
        }}

        /* Navigation tabs: muted text and amber active highlight */
        div[role="tablist"] {{
            border-bottom: 2px solid {GRID_DARK_GRAY} !important;
            gap: 0.5rem;
        }}
        button[role="tab"],
        button[data-baseweb="tab"] {{
            background-color: transparent !important;
            color: {MUTED_TEXT} !important;
            font-weight: 600 !important;
            font-size: 0.98rem !important;
        }}
        button[role="tab"] p,
        button[role="tab"] span,
        button[data-baseweb="tab"] p,
        button[data-baseweb="tab"] span {{
            color: {MUTED_TEXT} !important;
        }}
        button[role="tab"]:hover,
        button[data-baseweb="tab"]:hover {{
            color: {ACCENT_PRIMARY} !important;
        }}
        button[role="tab"][aria-selected="true"],
        button[data-baseweb="tab"][aria-selected="true"] {{
            color: {ACCENT_SECONDARY} !important;
            border-bottom: 3px solid {ACCENT_SECONDARY} !important;
        }}
        button[role="tab"][aria-selected="true"] p,
        button[role="tab"][aria-selected="true"] span,
        button[data-baseweb="tab"][aria-selected="true"] p,
        button[data-baseweb="tab"][aria-selected="true"] span {{
            color: {ACCENT_SECONDARY} !important;
        }}
        div[data-testid="stTabHighlight"],
        div[data-baseweb="tab-highlight"] {{
            background-color: {ACCENT_SECONDARY} !important;
            height: 3px !important;
        }}

        /* Dark dataframe frame and tables */
        [data-testid="stDataFrame"],
        [data-testid="stDataFrame"] > div,
        [data-testid="stDataFrame"] iframe {{
            background-color: {PANEL_COLOR} !important;
            border-color: {GRID_DARK_GRAY} !important;
            border-radius: 8px !important;
        }}
        [data-testid="stTable"],
        [data-testid="stTable"] table,
        .stDataFrame table,
        .stDataFrame th,
        .stDataFrame td {{
            background-color: {PANEL_COLOR} !important;
            color: {TEXT_COLOR} !important;
            border-color: {GRID_DARK_GRAY} !important;
        }}
        [data-testid="stTable"] thead th,
        .stDataFrame th,
        [data-testid="stDataFrame"] [role="columnheader"] {{
            background-color: {CARD_SURFACE} !important;
            color: {ACCENT_PRIMARY} !important;
            font-weight: 700 !important;
        }}
        [data-testid="stTable"] tbody td,
        [data-testid="stDataFrame"] [role="gridcell"] {{
            background-color: {PANEL_COLOR} !important;
            color: {TEXT_COLOR} !important;
        }}

        /* Compact top spacing and KPI metric cards */
        .block-container {{
            padding-top: 1.1rem;
            padding-bottom: 2.2rem;
        }}
        div[data-testid="stMetric"] {{
            background-color: {PANEL_COLOR} !important;
            border: 1px solid {GRID_DARK_GRAY} !important;
            border-radius: 10px;
            padding: 0.75rem 1rem;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.25);
        }}
        div[data-testid="stMetric"] label,
        div[data-testid="stMetric"] [data-testid="stMetricLabel"],
        div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
            color: {TEXT_COLOR} !important;
        }}
        div[data-testid="stMetric"] [data-testid="stMetricDelta"],
        div[data-testid="stMetric"] [data-testid="stMetricDelta"] > div {{
            background-color: {CARD_SURFACE} !important;
            color: {ACCENT_PRIMARY} !important;
            border-radius: 6px;
            padding: 0.1rem 0.45rem;
        }}

        /* Finding takeaway box */
        .finding-box {{
            background-color: {PANEL_COLOR};
            border: 1px solid {GRID_DARK_GRAY};
            border-left: 4px solid {ACCENT_PRIMARY};
            border-radius: 6px;
            padding: 0.75rem 1rem;
            margin-top: 0.45rem;
            margin-bottom: 0.85rem;
            color: {TEXT_COLOR} !important;
            font-size: 0.97rem;
        }}
        .finding-label {{
            color: {ACCENT_SECONDARY} !important;
            font-weight: 700;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

# Configure Matplotlib & Seaborn defaults for dark surfaces, light text, and subtle gridlines
plt.rcParams.update(
    {
        "figure.facecolor": BG_COLOR,
        "axes.facecolor": PANEL_COLOR,
        "axes.edgecolor": "#475569",
        "axes.labelcolor": TEXT_COLOR,
        "axes.titlecolor": TEXT_COLOR,
        "xtick.color": TEXT_COLOR,
        "ytick.color": TEXT_COLOR,
        "text.color": TEXT_COLOR,
        "axes.grid": True,
        "grid.color": GRID_DARK_GRAY,
        "grid.linestyle": "--",
        "grid.linewidth": 0.8,
        "grid.alpha": 0.85,
        "legend.facecolor": PANEL_COLOR,
        "legend.edgecolor": "#475569",
        "legend.labelcolor": TEXT_COLOR,
    }
)


@st.cache_data
def load_dataset() -> pd.DataFrame:
    """Load the student social media CSV via a relative path and normalize column types."""
    data_path = Path(__file__).resolve().parent / "Social_media_impact_on_life.csv"
    df = pd.read_csv(data_path)

    if df.duplicated().sum() > 0:
        df = df.drop_duplicates().reset_index(drop=True)

    numeric_columns = [
        "Age",
        "Daily_Usage_Hours",
        "Weekend_Extra_Hours",
        "Sleep_Duration_Hours",
        "Sleep_Quality_Score",
        "Perceived_Stress_Score",
        "Mental_Health_Index",
        "Academic_Performance_GPA",
    ]
    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    if "Late_Night_Usage" in df.columns:
        if df["Late_Night_Usage"].dtype == object:
            df["Late_Night_Usage"] = (
                df["Late_Night_Usage"]
                .astype(str)
                .str.strip()
                .str.lower()
                .map({"true": True, "false": False, "yes": True, "no": False, "1": True, "0": False})
            )
        else:
            df["Late_Night_Usage"] = df["Late_Night_Usage"].astype(bool)

    return df


def render_finding(text: str) -> None:
    """Render a styled finding takeaway line below a chart."""
    st.markdown(
        f'<div class="finding-box"><span class="finding-label">Finding:</span> {text}</div>',
        unsafe_allow_html=True,
    )


def style_plotly(fig: go.Figure, height: int = 420) -> go.Figure:
    """Apply dark theme colors, subtle gridlines, and high-contrast legends to Plotly charts."""
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=BG_COLOR,
        plot_bgcolor=PANEL_COLOR,
        font=dict(color=TEXT_COLOR, size=13),
        title=dict(font=dict(color=TEXT_COLOR, size=16)),
        height=height,
        margin=dict(l=24, r=24, t=60, b=24),
        legend=dict(
            bgcolor=PANEL_COLOR,
            bordercolor="#475569",
            borderwidth=1,
            font=dict(color=TEXT_COLOR, size=12),
            title=dict(font=dict(color=ACCENT_PRIMARY, size=12)),
        ),
    )
    fig.update_xaxes(
        showgrid=True,
        gridcolor=GRID_DARK_GRAY,
        gridwidth=1,
        linecolor="#475569",
        tickfont=dict(color=TEXT_COLOR, size=12),
        title_font=dict(color=TEXT_COLOR, size=13),
        zeroline=False,
    )
    fig.update_yaxes(
        showgrid=True,
        gridcolor=GRID_DARK_GRAY,
        gridwidth=1,
        linecolor="#475569",
        tickfont=dict(color=TEXT_COLOR, size=12),
        title_font=dict(color=TEXT_COLOR, size=13),
        zeroline=False,
    )
    return fig


def make_trend_scatter(
    data: pd.DataFrame,
    x_col: str,
    y_col: str,
    x_label: str,
    y_label: str,
    title: str,
    point_color: str,
    line_color: str,
):
    """Create a dark-themed scatter plot with subtle gridlines, trendline, and clear legend."""
    corr_val = data[x_col].corr(data[y_col])
    fig, ax = plt.subplots(figsize=(7.6, 4.2), facecolor=BG_COLOR)
    ax.set_facecolor(PANEL_COLOR)
    ax.grid(True, color=GRID_DARK_GRAY, linestyle="--", linewidth=0.8, alpha=0.85)
    ax.set_axisbelow(True)

    ax.scatter(
        data[x_col],
        data[y_col],
        alpha=0.5,
        s=18,
        color=point_color,
        edgecolors="none",
        label="Students",
    )

    if len(data) >= 2 and data[x_col].nunique() > 1:
        slope, intercept = np.polyfit(data[x_col], data[y_col], 1)
        x_vals = np.linspace(data[x_col].min(), data[x_col].max(), 100)
        ax.plot(
            x_vals,
            slope * x_vals + intercept,
            color=line_color,
            linewidth=2.4,
            label=f"Linear Trend (r = {corr_val:.2f})",
        )

    ax.set_title(title, color=TEXT_COLOR, fontsize=12.5, fontweight="bold", pad=10)
    ax.set_xlabel(x_label, color=TEXT_COLOR, fontsize=11)
    ax.set_ylabel(y_label, color=TEXT_COLOR, fontsize=11)
    ax.tick_params(colors=TEXT_COLOR)
    for spine in ax.spines.values():
        spine.set_color("#475569")

    leg = ax.legend(
        facecolor=PANEL_COLOR,
        edgecolor="#475569",
        framealpha=0.95,
        fontsize=10,
    )
    for text in leg.get_texts():
        text.set_color(TEXT_COLOR)

    plt.tight_layout()
    return fig, corr_val


df_full = load_dataset()

academic_options = sorted(df_full["Academic_Level"].dropna().unique().tolist())
platform_options = sorted(df_full["Primary_Platform"].dropna().unique().tolist())
min_usage = float(np.floor(df_full["Daily_Usage_Hours"].min() * 10) / 10)
max_usage = float(np.ceil(df_full["Daily_Usage_Hours"].max() * 10) / 10)

if "filter_epoch" not in st.session_state:
    st.session_state.filter_epoch = 0


def reset_filters() -> None:
    """Increment filter epoch to cleanly reset all sidebar widgets to default ranges."""
    st.session_state.filter_epoch += 1


epoch = st.session_state.filter_epoch

# Sidebar containing all four required filters plus a simple reset button
with st.sidebar:
    st.header("Filter Controls")
    st.caption("Slice student survey records across habits and academic groups.")

    selected_academic = st.multiselect(
        "1. Academic Level",
        options=academic_options,
        default=academic_options,
        key=f"acad_{epoch}",
    )

    selected_platform = st.multiselect(
        "2. Primary Platform",
        options=platform_options,
        default=platform_options,
        key=f"plat_{epoch}",
    )

    selected_usage_range = st.slider(
        "3. Daily Usage Hours",
        min_value=min_usage,
        max_value=max_usage,
        value=(min_usage, max_usage),
        step=0.1,
        key=f"usage_{epoch}",
    )

    selected_late_night = st.radio(
        "4. Late-Night Usage",
        options=["All Students", "Late-Night Users (Yes)", "Non-Late-Night Users (No)"],
        index=0,
        key=f"late_{epoch}",
    )

    st.button("Reset All Filters", on_click=reset_filters)

# Apply active filters cleanly
df = df_full.copy()
if selected_academic:
    df = df[df["Academic_Level"].isin(selected_academic)]
else:
    df = df.iloc[0:0]

if selected_platform and len(df) > 0:
    df = df[df["Primary_Platform"].isin(selected_platform)]
elif len(df) > 0:
    df = df.iloc[0:0]

if len(df) > 0:
    low_hr, high_hr = selected_usage_range
    df = df[(df["Daily_Usage_Hours"] >= low_hr) & (df["Daily_Usage_Hours"] <= high_hr)]

    if selected_late_night == "Late-Night Users (Yes)":
        df = df[df["Late_Night_Usage"] == True]  # noqa: E712
    elif selected_late_night == "Non-Late-Night Users (No)":
        df = df[df["Late_Night_Usage"] == False]  # noqa: E712

# Top Header & Short Description
st.title("Student Social Media Impact on Life and Academic Performance")
st.caption(
    "Interactive exploratory analysis of 4,500 student survey records examining social media habits, "
    "sleep duration, perceived stress, mental well-being, and academic GPA."
)

# Top 4 KPI Metric Cards
m1, m2, m3, m4 = st.columns(4)
has_rows = len(df) > 0

if has_rows:
    share_pct = (len(df) / len(df_full)) * 100
    m1.metric("Filtered Students", f"{len(df):,}", delta=f"{share_pct:.1f}% of dataset")
    m2.metric("Avg Daily Usage", f"{df['Daily_Usage_Hours'].mean():.2f} hrs")
    m3.metric("Avg Sleep Duration", f"{df['Sleep_Duration_Hours'].mean():.2f} hrs")
    m4.metric("Avg Academic GPA", f"{df['Academic_Performance_GPA'].mean():.2f}")
else:
    m1.metric("Filtered Students", "0", delta="0.0% of dataset")
    m2.metric("Avg Daily Usage", "—")
    m3.metric("Avg Sleep Duration", "—")
    m4.metric("Avg Academic GPA", "—")
    st.warning("No student records match the current filter combination. Click **Reset All Filters** in the sidebar.")

# 5 Main Dashboard Tabs
tab_overview, tab_impact_plat, tab_usage_rel, tab_groups, tab_findings = st.tabs(
    [
        "Overview & Data",
        "Impact & Platforms",
        "Usage vs. Sleep, Stress & GPA",
        "Group & Impact Comparisons",
        "Findings & Conclusion",
    ]
)

with tab_overview:
    st.markdown("### 1. Dataset Overview & Data Quality Snapshot")
    st.write(
        "Summary of the student social media survey dataset (`Social_media_impact_on_life.csv`) after applying your active filters."
    )

    missing_cnt = int(df.isnull().sum().sum()) if has_rows else 0
    dup_cnt = int(df.duplicated().sum()) if has_rows else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Rows (Filtered)", f"{len(df):,}")
    c2.metric("Columns Tracked", f"{df.shape[1]}")
    c3.metric("Missing Values", f"{missing_cnt:,}")
    c4.metric("Duplicate Rows", f"{dup_cnt:,}")

    col_guide = pd.DataFrame(
        {
            "Column Group": [
                "Demographics",
                "Usage Habits",
                "Sleep & Well-Being",
                "Academic & Impact",
            ],
            "Key Columns": [
                "Student_ID, Age, Gender, Academic_Level",
                "Primary_Platform, Daily_Usage_Hours, Weekend_Extra_Hours, Late_Night_Usage",
                "Sleep_Duration_Hours, Sleep_Quality_Score, Perceived_Stress_Score, Mental_Health_Index",
                "Academic_Performance_GPA, Overall_Impact",
            ],
        }
    )
    st.table(col_guide)

    render_finding(
        f"The filtered view contains {len(df):,} student records across {df.shape[1]} columns with {missing_cnt:,} missing values "
        f"and {dup_cnt:,} exact duplicate rows."
    )

    st.divider()

    st.markdown("### 2. Raw & Filtered Dataset Explorer")
    st.write("Toggle raw table inspection on or off to keep the main view clean while reviewing underlying student rows.")

    show_raw = st.checkbox("Show Raw Data Table", value=False)
    if show_raw and has_rows:
        with st.container(height=320):
            st.table(df.head(25))
        csv_bytes = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download Filtered CSV",
            data=csv_bytes,
            file_name="filtered_social_media_impact.csv",
            mime="text/csv",
        )
    elif show_raw:
        st.info("No rows available to display for the active filter selection.")

with tab_impact_plat:
    if not has_rows:
        st.info("Select at least one Academic Level and Primary Platform or click **Reset All Filters**.")
    else:
        st.markdown("### 1. Overall Social Media Impact Distribution")
        st.write("Shows how students classify the overall effect of social media as Beneficial, Neutral, or Negative.")

        impact_order = ["Beneficial", "Neutral", "Negative"]
        impact_counts = (
            df["Overall_Impact"]
            .value_counts()
            .reindex([k for k in impact_order if k in df["Overall_Impact"].unique()])
        )
        impact_df = pd.DataFrame(
            {
                "Overall_Impact": impact_counts.index,
                "Students": impact_counts.values,
                "Share (%)": np.round((impact_counts.values / len(df)) * 100, 1),
            }
        )

        fig_impact = px.bar(
            impact_df,
            x="Overall_Impact",
            y="Students",
            color="Overall_Impact",
            color_discrete_map=IMPACT_PALETTE,
            text="Share (%)",
            title="Student Count and Share by Overall Social Media Impact",
        )
        fig_impact.update_traces(
            texttemplate="%{text}%",
            textposition="outside",
            textfont=dict(color=TEXT_COLOR, size=12),
        )
        fig_impact.update_layout(
            legend_title_text="Impact Category",
            xaxis_title="Overall Impact",
            yaxis_title="Number of Students",
        )
        st.plotly_chart(style_plotly(fig_impact, height=400), use_container_width=True)

        top_impact = impact_df.iloc[0]
        neg_share = (
            impact_df.loc[impact_df["Overall_Impact"] == "Negative", "Share (%)"].values[0]
            if "Negative" in impact_df["Overall_Impact"].values
            else 0.0
        )
        render_finding(
            f"Within the current selection ({len(df):,} students), '{top_impact['Overall_Impact']}' is the largest category at "
            f"{top_impact['Share (%)']}% ({int(top_impact['Students']):,} students), while Negative impact accounts for {neg_share}%."
        )

        st.divider()

        st.markdown("### 2. Most Common Primary Platforms Among Students")
        st.write("Ranks primary social media platforms by student count to highlight which apps dominate daily habits.")

        plat_counts = df["Primary_Platform"].value_counts()
        plat_df = pd.DataFrame(
            {
                "Primary_Platform": plat_counts.index,
                "Students": plat_counts.values,
                "Share (%)": np.round((plat_counts.values / len(df)) * 100, 1),
            }
        )

        fig_plat = px.bar(
            plat_df.sort_values("Students", ascending=True),
            x="Students",
            y="Primary_Platform",
            orientation="h",
            text="Share (%)",
            title="Primary Social Media Platforms by Student Volume",
        )
        fig_plat.update_traces(
            marker_color=ACCENT_PRIMARY,
            texttemplate="%{text}%",
            textposition="outside",
            textfont=dict(color=TEXT_COLOR, size=12),
        )
        fig_plat.update_layout(xaxis_title="Number of Students", yaxis_title="Primary Platform")
        st.plotly_chart(style_plotly(fig_plat, height=430), use_container_width=True)

        top_plat = plat_df.iloc[0]
        second_clause = (
            f", followed closely by '{plat_df.iloc[1]['Primary_Platform']}' ({plat_df.iloc[1]['Share (%)']}%)"
            if len(plat_df) > 1
            else ""
        )
        render_finding(
            f"'{top_plat['Primary_Platform']}' leads student adoption in the active view with {int(top_plat['Students']):,} students "
            f"({top_plat['Share (%)']}%){second_clause}."
        )

with tab_usage_rel:
    if not has_rows:
        st.info("Select at least one Academic Level and Primary Platform or click **Reset All Filters**.")
    else:
        st.markdown("### 1. Daily Usage Hours vs. Sleep Duration")
        st.write("Examines whether higher daily social media hours align with shorter nightly sleep.")

        fig_s1, r_sleep = make_trend_scatter(
            df,
            x_col="Daily_Usage_Hours",
            y_col="Sleep_Duration_Hours",
            x_label="Daily Usage Hours",
            y_label="Sleep Duration (Hours)",
            title="Daily Social Media Usage vs. Sleep Duration",
            point_color=ACCENT_PRIMARY,
            line_color=ACCENT_SECONDARY,
        )
        st.pyplot(fig_s1, use_container_width=True)
        plt.close(fig_s1)

        render_finding(
            f"Daily usage and sleep duration show a correlation of r = {r_sleep:.2f} in the filtered group "
            f"(average sleep: {df['Sleep_Duration_Hours'].mean():.2f} hrs), indicating whether heavier screen time tracks with reduced rest."
        )

        st.divider()

        st.markdown("### 2. Daily Usage Hours vs. Perceived Stress Score")
        st.write("Checks whether students logging more hours on social media report higher perceived stress.")

        fig_s2, r_stress = make_trend_scatter(
            df,
            x_col="Daily_Usage_Hours",
            y_col="Perceived_Stress_Score",
            x_label="Daily Usage Hours",
            y_label="Perceived Stress Score",
            title="Daily Usage Hours vs. Perceived Stress Score",
            point_color=ACCENT_SECONDARY,
            line_color=ACCENT_PRIMARY,
        )
        st.pyplot(fig_s2, use_container_width=True)
        plt.close(fig_s2)

        render_finding(
            f"Daily usage hours correlate with perceived stress at r = {r_stress:.2f} "
            f"(average stress score: {df['Perceived_Stress_Score'].mean():.2f}), showing the linear trend across active students."
        )

        st.divider()

        st.markdown("### 3. Daily Usage Hours vs. Academic Performance (GPA)")
        st.write("Evaluates how daily social media usage relates to student GPA across the active selection.")

        fig_s3, r_gpa = make_trend_scatter(
            df,
            x_col="Daily_Usage_Hours",
            y_col="Academic_Performance_GPA",
            x_label="Daily Usage Hours",
            y_label="Academic Performance GPA",
            title="Daily Social Media Usage vs. Academic Performance (GPA)",
            point_color=ACCENT_PRIMARY,
            line_color=ACCENT_SECONDARY,
        )
        st.pyplot(fig_s3, use_container_width=True)
        plt.close(fig_s3)

        render_finding(
            f"Daily usage hours and GPA show a correlation of r = {r_gpa:.2f} (average GPA: {df['Academic_Performance_GPA'].mean():.2f}), "
            "suggesting that usage volume alone explains only part of GPA variation without considering study habits and impact perception."
        )

with tab_groups:
    if not has_rows:
        st.info("Select at least one Academic Level and Primary Platform or click **Reset All Filters**.")
    else:
        st.markdown("### 1. Mental Health Index & Perceived Stress by Academic Level")
        st.write("Compares mean mental well-being and stress scores across High School, Undergraduate, and Postgraduate cohorts.")

        acad_summary = (
            df.groupby("Academic_Level", as_index=False)[["Mental_Health_Index", "Perceived_Stress_Score"]]
            .mean()
            .round(2)
        )
        acad_melted = acad_summary.melt(
            id_vars="Academic_Level",
            value_vars=["Mental_Health_Index", "Perceived_Stress_Score"],
            var_name="Metric",
            value_name="Average_Score",
        )
        acad_melted["Metric"] = acad_melted["Metric"].replace(
            {
                "Mental_Health_Index": "Mental Health Index",
                "Perceived_Stress_Score": "Perceived Stress Score",
            }
        )

        fig_acad = px.bar(
            acad_melted,
            x="Academic_Level",
            y="Average_Score",
            color="Metric",
            barmode="group",
            text="Average_Score",
            color_discrete_map={
                "Mental Health Index": ACCENT_PRIMARY,
                "Perceived Stress Score": ACCENT_SECONDARY,
            },
            title="Average Mental Health Index and Perceived Stress Score by Academic Level",
        )
        fig_acad.update_traces(
            texttemplate="%{text:.1f}",
            textposition="outside",
            textfont=dict(color=TEXT_COLOR, size=12),
        )
        fig_acad.update_layout(
            legend_title_text="Well-Being Metric",
            xaxis_title="Academic Level",
            yaxis_title="Average Score",
        )
        st.plotly_chart(style_plotly(fig_acad, height=420), use_container_width=True)

        highest_stress_lvl = acad_summary.sort_values("Perceived_Stress_Score", ascending=False).iloc[0]
        render_finding(
            f"'{highest_stress_lvl['Academic_Level']}' students record the highest average stress score ({highest_stress_lvl['Perceived_Stress_Score']:.2f}) "
            f"with a Mental Health Index of {highest_stress_lvl['Mental_Health_Index']:.2f} in the filtered view."
        )

        st.divider()

        st.markdown("### 2. Stress & Mental Well-Being Across Primary Platforms")
        st.write("Compares average perceived stress and mental health index scores across platforms.")

        plat_wb = (
            df.groupby("Primary_Platform")[["Perceived_Stress_Score", "Mental_Health_Index"]]
            .mean()
            .sort_values("Perceived_Stress_Score", ascending=False)
            .round(2)
        )

        fig_pwb, axes_pwb = plt.subplots(1, 2, figsize=(10.5, 4.3), facecolor=BG_COLOR, sharey=True)
        for idx, (ax_p, col_name, bar_color, sub_title, x_lbl) in enumerate(
            [
                (axes_pwb[0], "Perceived_Stress_Score", ACCENT_SECONDARY, "Mean Perceived Stress Score", "Stress Score"),
                (axes_pwb[1], "Mental_Health_Index", ACCENT_PRIMARY, "Mean Mental Health Index", "Well-Being Score"),
            ]
        ):
            ax_p.set_facecolor(PANEL_COLOR)
            ax_p.grid(True, axis="x", color=GRID_DARK_GRAY, linestyle="--", linewidth=0.8, alpha=0.85)
            ax_p.set_axisbelow(True)
            ax_p.barh(plat_wb.index, plat_wb[col_name], color=bar_color)
            ax_p.set_title(sub_title, color=TEXT_COLOR, fontsize=11, fontweight="bold")
            ax_p.set_xlabel(x_lbl, color=TEXT_COLOR)
            ax_p.tick_params(colors=TEXT_COLOR)
            for spine in ax_p.spines.values():
                spine.set_color("#475569")
            if idx == 0:
                ax_p.invert_yaxis()

        plt.suptitle(
            "Perceived Stress and Mental Health Index by Primary Platform",
            color=TEXT_COLOR,
            fontsize=12.5,
            fontweight="bold",
            y=1.02,
        )
        plt.tight_layout()
        st.pyplot(fig_pwb, use_container_width=True)
        plt.close(fig_pwb)

        top_stress_plat = plat_wb.index[0]
        render_finding(
            f"'{top_stress_plat}' posts the highest mean stress score ({plat_wb.loc[top_stress_plat, 'Perceived_Stress_Score']:.2f}) "
            f"and a mean Mental Health Index of {plat_wb.loc[top_stress_plat, 'Mental_Health_Index']:.2f} among selected records."
        )

        st.divider()

        st.markdown("### 3. Academic Performance (GPA) by Overall Impact Group")
        st.write("Compares GPA distributions across students reporting Beneficial, Neutral, or Negative overall impact.")

        box_order = [k for k in ["Beneficial", "Neutral", "Negative"] if k in df["Overall_Impact"].unique()]
        box_palette = [IMPACT_PALETTE.get(k, ACCENT_PRIMARY) for k in box_order]

        fig_gpa_box, ax_gpa_box = plt.subplots(figsize=(7.6, 4.2), facecolor=BG_COLOR)
        ax_gpa_box.set_facecolor(PANEL_COLOR)
        ax_gpa_box.grid(True, axis="y", color=GRID_DARK_GRAY, linestyle="--", linewidth=0.8, alpha=0.85)
        ax_gpa_box.set_axisbelow(True)
        sns.boxplot(
            data=df,
            x="Overall_Impact",
            y="Academic_Performance_GPA",
            order=box_order,
            palette=box_palette,
            ax=ax_gpa_box,
        )
        ax_gpa_box.set_title(
            "Academic Performance (GPA) Across Overall Impact Categories",
            color=TEXT_COLOR,
            fontsize=12.5,
            fontweight="bold",
            pad=10,
        )
        ax_gpa_box.set_xlabel("Overall Impact Category", color=TEXT_COLOR)
        ax_gpa_box.set_ylabel("Academic Performance GPA", color=TEXT_COLOR)
        ax_gpa_box.tick_params(colors=TEXT_COLOR)
        for spine in ax_gpa_box.spines.values():
            spine.set_color("#475569")
        plt.tight_layout()
        st.pyplot(fig_gpa_box, use_container_width=True)
        plt.close(fig_gpa_box)

        gpa_means = df.groupby("Overall_Impact")["Academic_Performance_GPA"].mean().round(2)
        render_finding(
            "Mean GPA across impact groups is "
            + ", ".join([f"{grp}: {val:.2f}" for grp, val in gpa_means.items()])
            + ", showing how perceived social media impact aligns with academic performance."
        )

with tab_findings:
    st.markdown("### 1. Key Analytical Takeaways (Live Filtered Snapshot)")
    st.write(
        "Structured synthesis combining core exploratory insights with real-time metrics from your current filter selection."
    )

    f_col1, f_col2, f_col3 = st.columns(3)
    if has_rows:
        f_col1.metric("Active Sample Size", f"{len(df):,} students")
        f_col2.metric("Mean Stress Score", f"{df['Perceived_Stress_Score'].mean():.2f}")
        f_col3.metric("Mean Mental Health Index", f"{df['Mental_Health_Index'].mean():.2f}")
    else:
        f_col1.metric("Active Sample Size", "0 students")
        f_col2.metric("Mean Stress Score", "—")
        f_col3.metric("Mean Mental Health Index", "—")

    render_finding(
        "Impact & Platform Concentration: Student perceptions split across Beneficial, Neutral, and Negative categories while clustering "
        "around a small set of dominant primary platforms—making targeted habit tracking more practical than generic screen-time bans."
    )
    render_finding(
        "Usage vs. Rest, Stress & GPA: Higher daily social media usage interacts with sleep duration, perceived stress, and GPA in nuanced ways, "
        "showing that behavioral context (such as late-night usage and self-reported impact) matters alongside total hours."
    )
    render_finding(
        "Cohort & Impact Differences: Stress, mental well-being, and GPA vary across academic levels, primary platforms, and perceived impact groups, "
        "helping pinpoint which student segments benefit most from healthier digital boundaries."
    )

    st.divider()

    st.markdown("### 2. Practical Recommendation & Next Steps")
    render_finding(
        "Actionable Suggestion: Encourage students—especially heavy daily and late-night users—to set a consistent wind-down cutoff before sleep "
        "and audit how their primary platform affects focus and stress during peak study weeks."
    )