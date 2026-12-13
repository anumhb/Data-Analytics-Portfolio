import streamlit as st

def apply_dark_theme():
    """Applies sleek dark cards, cyan active tabs, and clean buttons on top of Streamlit's native dark base."""
    st.markdown("""
    <style>
        /* Custom KPI Metric Cards */
        [data-testid="stMetric"] {
            background-color: #161B22;
            border: 1px solid #30363D;
            border-left: 4px solid #00D4FF;
            border-radius: 8px;
            padding: 14px 18px;
        }
        [data-testid="stMetricValue"] {
            color: #00D4FF !important;
            font-weight: 700 !important;
        }

        /* Tabs Bar & Active Tab Highlight */
        .stTabs [data-baseweb="tab-list"] {
            background-color: #161B22;
            border-radius: 8px;
            padding: 6px;
            border: 1px solid #30363D;
            gap: 8px;
        }
        .stTabs [data-baseweb="tab"] {
            border-radius: 6px;
            padding: 8px 16px;
            font-weight: 600;
        }
        .stTabs [aria-selected="true"] {
            background-color: #00D4FF !important;
            color: #0E1117 !important;
        }
        .stTabs [aria-selected="true"] p {
            color: #0E1117 !important;
            font-weight: 700 !important;
        }

        /* Buttons */
        .stButton > button {
            background-color: #1F2937;
            color: #00D4FF;
            border: 1px solid #00D4FF;
            border-radius: 6px;
            font-weight: 600;
            padding: 0.45rem 1.1rem;
        }
        .stButton > button:hover {
            background-color: #00D4FF;
            color: #0E1117;
        }
    </style>
    """, unsafe_allow_html=True)


def style_plotly_dark(fig, x_title="", y_title=""):
    """Forces crisp axis titles, tick labels, and visible subtle gridlines on any Plotly figure."""
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#161B22",
        plot_bgcolor="#0E1117",
        font=dict(color="#F0F6FC", size=13),
        title_font=dict(color="#F0F6FC", size=17),
        xaxis=dict(
            title=dict(text=x_title, font=dict(color="#F0F6FC", size=13)),
            tickfont=dict(color="#CBD5E1", size=12),
            showgrid=True,
            gridcolor="#30363D",
            linecolor="#475569",
            zerolinecolor="#475569"
        ),
        yaxis=dict(
            title=dict(text=y_title, font=dict(color="#F0F6FC", size=13)),
            tickfont=dict(color="#CBD5E1", size=12),
            showgrid=True,
            gridcolor="#30363D",
            linecolor="#475569",
            zerolinecolor="#475569"
        ),
        legend=dict(
            bgcolor="#161B22",
            bordercolor="#30363D",
            borderwidth=1,
            font=dict(color="#F0F6FC")
        ),
        margin=dict(l=50, r=30, t=55, b=50)
    )
    return fig