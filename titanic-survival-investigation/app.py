import os
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from scipy.stats import chi2_contingency, kruskal, mannwhitneyu
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from statsmodels.stats.proportion import proportions_ztest
from theme_utils import apply_dark_theme, style_plotly_dark

# ------------------------------------------------------------------------------
# 1. PAGE CONFIG & DARK THEME
# ------------------------------------------------------------------------------
st.set_page_config(
    page_title="Titanic Survival & Socio-Behavioral Investigation",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="expanded",
)
apply_dark_theme()

# ------------------------------------------------------------------------------
# 2. DATA LOADING (CACHED)
# ------------------------------------------------------------------------------
@st.cache_data
def load_data():
    candidates = [
        os.path.join("data", "titanic_cleaned.csv"),
        os.path.join("..", "data", "titanic_cleaned.csv"),
        "titanic_cleaned.csv",
    ]
    for path in candidates:
        if os.path.exists(path):
            df = pd.read_csv(path)
            return df
    st.error("Could not find `titanic_cleaned.csv`. Make sure Cell 18 exported it to `data/titanic_cleaned.csv`.")
    st.stop()


df_raw = load_data()

# ------------------------------------------------------------------------------
# 3. LIGHTWEIGHT INTERPRETABLE MODEL (FOR TAB 4 WHAT-IF EXPLORER)
# ------------------------------------------------------------------------------
@st.cache_resource
def train_logistic_baseline(data: pd.DataFrame):
    model_df = data[["Survived", "Pclass", "Sex", "Age", "Fare_Per_Person", "Has_Cabin", "Family_Size"]].copy()
    model_df["Is_Female"] = (model_df["Sex"] == "female").astype(int)
    features = ["Pclass", "Is_Female", "Age", "Fare_Per_Person", "Has_Cabin", "Family_Size"]
    X = model_df[features]
    y = model_df["Survived"]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    clf = LogisticRegression(max_iter=500, random_state=42)
    clf.fit(X_scaled, y)
    return clf, scaler, features


clf, scaler, model_features = train_logistic_baseline(df_raw)

# ------------------------------------------------------------------------------
# 4. HEADER BANNER
# ------------------------------------------------------------------------------
st.title("🚢 Titanic Survival & Socio-Behavioral Investigation")
st.caption("Project #3 · End-to-End EDA, 15 Research Questions, 6 Formal Hypothesis Tests & Interactive Survival Explorer")

# ------------------------------------------------------------------------------
# 5. SIDEBAR FILTERS (5 FILTERS, 4 DISTINCT WIDGET TYPES)
# ------------------------------------------------------------------------------
with st.sidebar:
    st.header("🎛️ Cohort Filters")

    # 1) Sex — Segmented Control (All | Female | Male)
    sex_choice = st.segmented_control(
        "Gender (Sex)",
        options=["All", "Female", "Male"],
        default="All",
    )

    # 2) Pclass — Clickable Pills
    class_map = {1: "1st Class", 2: "2nd Class", 3: "3rd Class"}
    rev_class_map = {v: k for k, v in class_map.items()}
    selected_class_labels = st.pills(
        "Passenger Class",
        options=["1st Class", "2nd Class", "3rd Class"],
        selection_mode="multi",
        default=["1st Class", "2nd Class", "3rd Class"],
    )
    selected_classes = [rev_class_map[c] for c in selected_class_labels] if selected_class_labels else [1, 2, 3]

    # 3) Age Range — Slider
    min_age, max_age = int(df_raw["Age"].min()), int(np.ceil(df_raw["Age"].max()))
    age_range = st.slider("Age Range (Years)", min_age, max_age, (min_age, max_age))

    # 4) Embarked — Multiselect
    all_ports = sorted(df_raw["Embarked"].dropna().unique().tolist())
    selected_ports = st.multiselect("Embarkation Port", options=all_ports, default=all_ports)

    # 5) Travel_Group — Multiselect
    all_groups = df_raw["Travel_Group"].dropna().unique().tolist()
    selected_groups = st.multiselect("Travel Group", options=all_groups, default=all_groups)

# Apply Filters
df = df_raw.copy()
if sex_choice == "Female":
    df = df[df["Sex"] == "female"]
elif sex_choice == "Male":
    df = df[df["Sex"] == "male"]

df = df[df["Pclass"].isin(selected_classes)]
df = df[(df["Age"] >= age_range[0]) & (df["Age"] <= age_range[1])]
if selected_ports:
    df = df[df["Embarked"].isin(selected_ports)]
if selected_groups:
    df = df[df["Travel_Group"].isin(selected_groups)]

if len(df) == 0:
    st.warning("No passengers match the selected filters. Adjust your sidebar filters to view results.")
    st.stop()

# ------------------------------------------------------------------------------
# 6. FOUR-TAB NAVIGATION
# ------------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Executive Overview",
    "🔍 Deep Visual EDA",
    "🧪 Hypothesis Testing Lab",
    "🧭 What-If Survival Explorer",
])

# ==============================================================================
# TAB 1: EXECUTIVE OVERVIEW (6 KPI CARDS + INTRO + DOWNLOAD + DATA GUIDE)
# ==============================================================================
with tab1:
    total_n = len(df)
    surv_n = int(df["Survived"].sum())
    surv_rate = (surv_n / total_n) * 100

    f_sub = df[df["Sex"] == "female"]["Survived"]
    m_sub = df[df["Sex"] == "male"]["Survived"]
    f_rate = f"{f_sub.mean()*100:.1f}%" if len(f_sub) > 0 else "N/A"
    m_rate = f"{m_sub.mean()*100:.1f}%" if len(m_sub) > 0 else "N/A"

    p1_sub = df[df["Pclass"] == 1]["Survived"]
    p3_sub = df[df["Pclass"] == 3]["Survived"]
    if len(p1_sub) > 0 and len(p3_sub) > 0:
        class_gap = f"+{(p1_sub.mean() - p3_sub.mean())*100:.1f}%"
    else:
        class_gap = "N/A"

    med_fare = df["Fare_Per_Person"].median()

    # Row 1 (3 KPI Cards)
    r1c1, r1c2, r1c3 = st.columns(3)
    r1c1.metric("Total Passengers", f"{total_n:,}", f"{total_n/len(df_raw)*100:.1f}% of full dataset")
    r1c2.metric("Overall Survival Rate", f"{surv_rate:.1f}%", f"{surv_n:,} survived")
    r1c3.metric("Median Individual Fare", f"${med_fare:.2f}", "Adjusted by Ticket_Group_Size")

    # Row 2 (3 KPI Cards)
    r2c1, r2c2, r2c3 = st.columns(3)
    r2c1.metric("Female Survival Rate", f_rate, f"n = {len(f_sub):,}")
    r2c2.metric("Male Survival Rate", m_rate, f"n = {len(m_sub):,}")
    r2c3.metric("1st vs. 3rd Class Gap", class_gap, "Wealth survival advantage")

    st.markdown("### Project Snapshot")
    st.info(
        "This investigation audits, cleans, and analyzes **891 Titanic passenger records**—fixing **177 missing ages** "
        "via 2-step `Title + Pclass` median imputation, flagging **15 zero-fare anomalies** (`Is_Zero_Fare`), and "
        "computing true individual fares (`Fare_Per_Person`) across shared bookings. All 6 formal hypothesis tests "
        "are evaluated at **α = 0.05**."
    )

    dl_col, _ = st.columns([1.4, 3])
    with dl_col:
        st.download_button(
            label="⬇️ Download Filtered Cleaned CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="titanic_filtered_cleaned.csv",
            mime="text/csv",
        )

    with st.expander("📋 Dataset Preview & Engineered Column Guide"):
        col_guide = pd.DataFrame([
            ["Fare_Per_Person", "Raw ticket Fare divided by Ticket_Group_Size to show true individual cost."],
            ["Ticket_Group_Size", "Total passengers sharing the exact same Ticket number."],
            ["Travel_Group", "Family size bucket: Solo (1), Small Family (2-4), or Large Family (5+)."],
            ["Title_Group", "Social title parsed from Name, separating Officers/Professionals from Royalty/Nobility."],
            ["Has_Cabin / Deck", "Binary flag indicating recorded cabin presence and deck letter (A–T)."],
            ["Is_Zero_Fare", "Flags the 15 original $0 fare anomalies preserved before median imputation."],
        ], columns=["Column", "Plain-English Meaning"])
        st.dataframe(col_guide, use_container_width=True, hide_index=True)
        st.dataframe(df.head(10), use_container_width=True)

# ==============================================================================
# TAB 2: DEEP VISUAL EDA (3 SUB-TABS, COMPACT 2-COLUMN GRIDS)
# ==============================================================================
with tab2:
    sub1, sub2, sub3 = st.tabs([
        "👥 Demographics & Evacuation Priority",
        "💰 Wealth, Tickets & Embarkation",
        "👨‍👩‍👧 Families, Titles & Distributions",
    ])

    # --- SUB-TAB 1 ---
    with sub1:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Survival Rate by Gender**")
            sex_df = df.groupby("Sex")["Survived"].mean().mul(100).reset_index()
            fig = px.bar(sex_df, x="Sex", y="Survived", text_auto=".1f", color="Sex",
                         color_discrete_map={"female": "#00E676", "male": "#00D4FF"})
            fig.update_traces(texttemplate="%{y:.1f}%", textposition="outside")
            fig.update_layout(showlegend=False, yaxis_range=[0, 105])
            st.plotly_chart(style_plotly_dark(fig, "Gender", "Survival Rate (%)"), use_container_width=True)
            st.caption("Females survived at drastically higher rates than males—reflecting 'women and children first'.")

        with c2:
            st.markdown("**Survival Rate by Ticket Class**")
            pc_df = df.groupby("Pclass")["Survived"].mean().mul(100).reset_index()
            pc_df["Label"] = pc_df["Pclass"].map({1: "1st Class", 2: "2nd Class", 3: "3rd Class"})
            fig = px.bar(pc_df, x="Label", y="Survived", text_auto=".1f",
                         color="Label", color_discrete_sequence=["#00E676", "#00D4FF", "#FF4D6D"])
            fig.update_traces(texttemplate="%{y:.1f}%", textposition="outside")
            fig.update_layout(showlegend=False, yaxis_range=[0, 105])
            st.plotly_chart(style_plotly_dark(fig, "Passenger Class", "Survival Rate (%)"), use_container_width=True)
            st.caption("A steep class hierarchy separated 1st-Class passengers from 2nd- and 3rd-Class travelers.")

        c3, c4 = st.columns(2)
        with c3:
            st.markdown("**Children (0–12) Survival by Class**")
            ch_df = df[df["Age_Group"] == "Child (0-12)"].groupby("Pclass")["Survived"].mean().mul(100).reset_index()
            if len(ch_df) > 0:
                ch_df["Label"] = ch_df["Pclass"].map({1: "1st Class", 2: "2nd Class", 3: "3rd Class"})
                fig = px.bar(ch_df, x="Label", y="Survived", color_discrete_sequence=["#FFB800"])
                fig.update_traces(texttemplate="%{y:.1f}%", textposition="outside")
                fig.update_layout(yaxis_range=[0, 110])
                st.plotly_chart(style_plotly_dark(fig, "Class", "Survival Rate (%)"), use_container_width=True)
                st.caption("Evacuation priority for children was much stronger in 1st and 2nd Class than in 3rd Class.")
            else:
                st.info("No children (0–12) in the current filter selection.")

        with c4:
            st.markdown("**Gender vs. Wealth: 3rd-Class Women vs. 1st-Class Men**")
            w3 = df_raw[(df_raw["Sex"] == "female") & (df_raw["Pclass"] == 3)]["Survived"].mean() * 100
            m1 = df_raw[(df_raw["Sex"] == "male") & (df_raw["Pclass"] == 1)]["Survived"].mean() * 100
            comp_df = pd.DataFrame({"Group": ["3rd-Class Women", "1st-Class Men"], "Rate": [w3, m1]})
            fig = px.bar(comp_df, x="Group", y="Rate", color="Group",
                         color_discrete_map={"3rd-Class Women": "#00E676", "1st-Class Men": "#00D4FF"})
            fig.update_traces(texttemplate="%{y:.1f}%", textposition="outside")
            fig.update_layout(showlegend=False, yaxis_range=[0, 100])
            st.plotly_chart(style_plotly_dark(fig, "Full-Dataset Benchmark", "Survival Rate (%)"), use_container_width=True)
            st.caption("Gender outweighed wealth: 3rd-class women survived at a higher rate than 1st-class men.")

    # --- SUB-TAB 2 ---
    with sub2:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Individual Fare Distribution by Outcome**")
            fig = px.box(df, x=df["Survived"].map({0: "Perished", 1: "Survived"}), y="Fare_Per_Person",
                         color=df["Survived"].map({0: "Perished", 1: "Survived"}),
                         color_discrete_map={"Perished": "#FF4D6D", "Survived": "#00E676"})
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_plotly_dark(fig, "Outcome", "Fare Per Person ($)"), use_container_width=True)
            st.caption("Survivors paid a higher typical individual fare even after dividing shared tickets.")

        with c2:
            st.markdown("**Survival Rate by Port × Class (3×3 Heatmap)**")
            piv = df_raw.pivot_table(index="Embarked", columns="Pclass", values="Survived", aggfunc="mean") * 100
            fig = px.imshow(piv, text_auto=".1f", color_continuous_scale="Tealgrn", zmin=0, zmax=100,
                            labels=dict(x="Passenger Class", y="Embarkation Port", color="Survival %"))
            st.plotly_chart(style_plotly_dark(fig, "Passenger Class", "Embarkation Port"), use_container_width=True)
            st.caption("Cherbourg (C) led overall mainly because a larger share of its passengers held 1st-Class tickets.")

        c3, c4 = st.columns(2)
        with c3:
            st.markdown("**Cabin Presence Inside Each Class**")
            cab_df = df.groupby(["Pclass", "Has_Cabin"])["Survived"].mean().mul(100).reset_index()
            cab_df["Cabin"] = cab_df["Has_Cabin"].map({0: "No Cabin", 1: "Has Cabin"})
            cab_df["Class"] = cab_df["Pclass"].map({1: "1st", 2: "2nd", 3: "3rd"})
            fig = px.bar(cab_df, x="Class", y="Survived", color="Cabin", barmode="group",
                         color_discrete_map={"No Cabin": "#64748B", "Has Cabin": "#00D4FF"})
            fig.update_layout(yaxis_range=[0, 105])
            st.plotly_chart(style_plotly_dark(fig, "Class", "Survival Rate (%)"), use_container_width=True)
            st.caption("Even inside the same ticket class, having a recorded cabin corresponded with higher survival.")

        with c4:
            st.markdown("**15 Zero-Fare ($0) Anomaly Audit**")
            zf = df_raw[df_raw["Is_Zero_Fare"] == 1]
            st.metric("Zero-Fare Passengers Surviving", f"{zf['Survived'].sum()} / {len(zf)}",
                      f"{zf['Survived'].mean()*100:.1f}% survival rate")
            st.dataframe(zf[["Name", "Sex", "Age", "Pclass", "Survived"]].head(6), use_container_width=True, hide_index=True)

    # --- SUB-TAB 3 ---
    with sub3:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Travel Group Survival (Inverted-U Pattern)**")
            tg_df = df.groupby("Travel_Group", observed=False)["Survived"].mean().mul(100).reset_index()
            fig = px.bar(tg_df, x="Travel_Group", y="Survived", color="Travel_Group",
                         color_discrete_sequence=["#FFB800", "#00E676", "#FF4D6D"])
            fig.update_traces(texttemplate="%{y:.1f}%", textposition="outside")
            fig.update_layout(showlegend=False, yaxis_range=[0, 100])
            st.plotly_chart(style_plotly_dark(fig, "Travel Group", "Survival Rate (%)"), use_container_width=True)
            st.caption("Small families (2–4) outperformed both solo travelers and large families (5+).")

        with c2:
            st.markdown("**Survival Rate by Granular Social Title**")
            if "Title_Group" in df.columns:
                t_df = df.groupby("Title_Group")["Survived"].mean().mul(100).sort_values(ascending=True).reset_index()
                fig = px.bar(t_df, x="Survived", y="Title_Group", orientation="h", color_discrete_sequence=["#00D4FF"])
                fig.update_layout(xaxis_range=[0, 105])
                st.plotly_chart(style_plotly_dark(fig, "Survival Rate (%)", "Title Group"), use_container_width=True)
                st.caption("Separating Officers/Professionals from Royalty/Nobility reveals distinct survival patterns.")

        c3, c4 = st.columns(2)
        with c3:
            st.markdown("**Age Distribution by Survival Outcome**")
            fig = px.histogram(df, x="Age", color=df["Survived"].map({0: "Perished", 1: "Survived"}),
                               nbins=25, barmode="overlay", opacity=0.7,
                               color_discrete_map={"Perished": "#FF4D6D", "Survived": "#00E676"})
            st.plotly_chart(style_plotly_dark(fig, "Age (Years)", "Passenger Count"), use_container_width=True)
            st.caption(f"Age skewness: {df['Age'].skew():.2f} (nearly balanced bell curve vs. heavily skewed fare).")

        with c4:
            st.markdown("**Feature Correlation with Survival**")
            num_cols = [c for c in ["Survived", "Pclass", "Age", "Fare_Per_Person", "Family_Size", "Is_Alone", "Has_Cabin", "Is_Zero_Fare"] if c in df.columns]
            corr_s = df[num_cols].corr()["Survived"].drop("Survived").sort_values()
            fig = px.bar(x=corr_s.values, y=corr_s.index, orientation="h",
                         color=corr_s.values > 0,
                         color_discrete_map={True: "#00E676", False: "#FF4D6D"})
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_plotly_dark(fig, "Pearson Correlation", "Feature"), use_container_width=True)
            st.caption("Highlights top linear signals alongside overlapping class/fare/cabin relationships.")

# ==============================================================================
# TAB 3: HYPOTHESIS TESTING LAB (SCORECARD + 6 EXPANDERS)
# ==============================================================================
with tab3:
    st.subheader("Formal Hypothesis Testing Scorecard (α = 0.05)")
    alpha = 0.05

    # Compute live on full dataset (authoritative proof)
    f_surv = df_raw.loc[df_raw["Survived"] == 1, "Fare_Per_Person"]
    f_died = df_raw.loc[df_raw["Survived"] == 0, "Fare_Per_Person"]
    u_stat, p_h2 = mannwhitneyu(f_surv, f_died, alternative="two-sided")

    ct_h3 = pd.crosstab(df_raw["Travel_Group"], df_raw["Survived"])
    chi2_h3, p_h3, _, _ = chi2_contingency(ct_h3)

    p1_only = df_raw[df_raw["Pclass"] == 1]
    z_h4, p_h4 = proportions_ztest(
        [p1_only.loc[p1_only["Has_Cabin"] == 1, "Survived"].sum(),
         p1_only.loc[p1_only["Has_Cabin"] == 0, "Survived"].sum()],
        [(p1_only["Has_Cabin"] == 1).sum(), (p1_only["Has_Cabin"] == 0).sum()],
    )

    h_stat, p_h5 = kruskal(
        df_raw.loc[df_raw["Pclass"] == 1, "Age"],
        df_raw.loc[df_raw["Pclass"] == 2, "Age"],
        df_raw.loc[df_raw["Pclass"] == 3, "Age"],
    )

    shared_g = df_raw[df_raw["Ticket_Group_Size"] > 1]
    solo_g = df_raw[df_raw["Ticket_Group_Size"] == 1]
    z_h6, p_h6 = proportions_ztest(
        [shared_g["Survived"].sum(), solo_g["Survived"].sum()],
        [len(shared_g), len(solo_g)],
    )

    scorecard = pd.DataFrame([
        ["Gender Predicts Survival Inside Every Class", "Chi-Square + Cramér's V", "< 0.001 (all 3 classes)", "Reject H₀ ✅"],
        ["Survivors Paid Higher Individual Fares", "Shapiro-Wilk → Mann-Whitney U", f"{p_h2:.2e}", "Reject H₀ ✅" if p_h2 < alpha else "Fail to Reject H₀"],
        ["Travel Group Size Impacts Survival", "Chi-Square Test", f"{p_h3:.2e}", "Reject H₀ ✅" if p_h3 < alpha else "Fail to Reject H₀"],
        ["Cabin Presence Boosts 1st-Class Survival", "Two-Proportion Z-Test", f"{p_h4:.4f}", "Reject H₀ ✅" if p_h4 < alpha else "Fail to Reject H₀"],
        ["Age Differs Across Ticket Classes", "Kruskal-Wallis H Test", f"{p_h5:.2e}", "Reject H₀ ✅" if p_h5 < alpha else "Fail to Reject H₀"],
        ["Shared-Ticket Groups Outperform Solo Travelers", "Two-Proportion Z-Test", f"{p_h6:.2e}", "Reject H₀ ✅" if p_h6 < alpha else "Fail to Reject H₀"],
    ], columns=["Research Claim", "Statistical Test", "p-value", "Verdict (α = 0.05)"])
    st.dataframe(scorecard, use_container_width=True, hide_index=True)

    st.markdown("### Detailed Test Breakdowns")
    with st.expander("1. Does Gender Predict Survival Inside Every Ticket Class?"):
        st.markdown("**H₀:** Survival is independent of Sex.  \n**H₁:** Survival depends on Sex.")
        st.write("Tested separately within 1st, 2nd, and 3rd Class using Chi-Square + Cramér's V. All three classes yield `p < 0.001`, confirming gender was a decisive driver across every socioeconomic tier.")

    with st.expander("2. Do Survivors Pay Higher Individual Fares (Fare_Per_Person)?"):
        st.markdown("**H₀:** Typical `Fare_Per_Person` is equal for survivors and non-survivors.  \n**H₁:** A real difference exists.")
        st.write(f"After proving non-normality with Shapiro-Wilk, **Mann-Whitney U** returned `U = {u_stat:.0f}, p = {p_h2:.2e}` (**Reject H₀**).")

    with st.expander("3. Does Travel Group Size Impact Survival?"):
        st.markdown("**H₀:** Survival is independent of `Travel_Group`.  \n**H₁:** Survival depends on `Travel_Group`.")
        st.write(f"Chi-Square Test returned `χ² = {chi2_h3:.2f}, p = {p_h3:.2e}` (**Reject H₀**), confirming the inverted-U survival advantage of small families (2–4).")

    with st.expander("4. Inside 1st Class Alone, Did Having a Recorded Cabin Boost Survival?"):
        st.markdown("**H₀:** Within 1st Class, survival % is equal for cabin vs. no-cabin passengers.  \n**H₁:** Survival % differs.")
        st.write(f"Two-Proportion Z-Test returned `Z = {z_h4:.2f}, p = {p_h4:.4f}` ({'Reject H₀' if p_h4 < alpha else 'Fail to Reject H₀'}).")

    with st.expander("5. Does Age Differ Across 1st, 2nd, and 3rd Class?"):
        st.markdown("**H₀:** Age distribution is identical across all 3 classes.  \n**H₁:** At least one class differs.")
        st.write(f"Kruskal-Wallis H Test returned `H = {h_stat:.2f}, p = {p_h5:.2e}` (**Reject H₀**).")

    with st.expander("6. Did Shared-Ticket Groups Survive Differently Than Solo Travelers?"):
        st.markdown("**H₀:** Survival % is equal for shared and solo tickets.  \n**H₁:** Survival % differs.")
        st.write(f"Two-Proportion Z-Test returned `Z = {z_h6:.2f}, p = {p_h6:.2e}` (**Reject H₀**).")

# ==============================================================================
# TAB 4: WHAT-IF SURVIVAL EXPLORER (LOGISTIC REGRESSION BASELINE)
# ==============================================================================
with tab4:
    st.subheader("🧭 What-If Survival Probability Explorer")
    st.caption("Powered by an interpretable Logistic Regression baseline (built on log-odds & probability from your Statistics module).")

    left, right = st.columns([1, 1.3])
    with left:
        sim_sex = st.segmented_control("Passenger Gender", ["Female", "Male"], default="Female", key="sim_sex")
        sim_pclass = st.pills("Ticket Class", ["1st Class", "2nd Class", "3rd Class"], default="2nd Class", key="sim_class")
        sim_age = st.slider("Age (Years)", 1, 80, 28, key="sim_age")
        sim_fare = st.slider("Individual Fare ($)", 5, 250, 30, key="sim_fare")
        sim_cabin = st.toggle("Has Recorded Cabin?", value=False, key="sim_cabin")
        sim_fam = st.slider("Total Family Size (incl. self)", 1, 11, 2, key="sim_fam")

    # Guard against deselected pills / segmented control returning None
    if sim_sex is None or sim_pclass is None:
        with right:
            st.warning("Please select both a **Passenger Gender** and a **Ticket Class** to calculate survival probability.")
        st.stop()

    pclass_num = {"1st Class": 1, "2nd Class": 2, "3rd Class": 3}.get(sim_pclass, 2)
    is_fem = 1 if sim_sex == "Female" else 0
    input_arr = np.array([[pclass_num, is_fem, sim_age, sim_fare, int(sim_cabin), sim_fam]])
    input_scaled = scaler.transform(input_arr)
    prob = clf.predict_proba(input_scaled)[0, 1] * 100

    with right:
        gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=prob,
            number={"suffix": "%", "font": {"color": "#00D4FF", "size": 46}},
            title={"text": "Estimated Survival Probability", "font": {"color": "#F0F6FC", "size": 16}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": "#CBD5E1"},
                "bar": {"color": "#00E676" if prob >= 50 else "#FF4D6D"},
                "bgcolor": "#161B22",
                "bordercolor": "#30363D",
            },
        ))
        gauge.update_layout(paper_bgcolor="#161B22", font=dict(color="#F0F6FC"), height=280, margin=dict(l=20, r=20, t=50, b=10))
        st.plotly_chart(gauge, use_container_width=True)

        if prob >= 50:
            st.success(f"**Verdict: Likely Survived** — Estimated probability of **{prob:.1f}%**.")
        else:
            st.error(f"**Verdict: High Risk** — Estimated probability of **{prob:.1f}%**.")

        st.caption("Tip: Gender & Class are the strongest drivers. Extreme profiles (like 1st-Class Female) sit near the flat top of the probability curve, so Age/Fare/Cabin changes show larger swings in 2nd Class or for Males.")

        # Feature Impact Chart (Transparent Weights)
        contributions = input_scaled[0] * clf.coef_[0]
        imp_df = pd.DataFrame({"Feature": ["Class", "Female", "Age", "Fare", "Has Cabin", "Family Size"],
                               "Impact": contributions}).sort_values("Impact")
        imp_fig = px.bar(imp_df, x="Impact", y="Feature", orientation="h",
                         title="What Drove This Estimate? (Log-Odds Contribution)",
                         color=imp_df["Impact"] > 0,
                         color_discrete_map={True: "#00E676", False: "#FF4D6D"})
        imp_fig.update_layout(showlegend=False, height=260)
        st.plotly_chart(style_plotly_dark(imp_fig, "Log-Odds Push", ""), use_container_width=True)