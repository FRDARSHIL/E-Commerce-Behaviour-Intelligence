
import streamlit as st
import pandas as pd
import joblib
import html as html_lib
import streamlit.components.v1 as components
import plotly.graph_objects as go

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="NEXUS | E-Commerce Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #080D18;
    --surface: #101827;
    --surface2: #142238;
    --border: rgba(137,166,205,.15);
    --blue: #568BFF;
    --cyan: #35D5DF;
    --green: #42D6A4;
    --purple: #A78BFA;
    --text: #F1F5FC;
    --muted: #8192AB;
}

.stApp {
    background:
        radial-gradient(ellipse at 15% -10%, rgba(46,104,194,.17), transparent 35%),
        radial-gradient(ellipse at 95% 15%, rgba(36,178,190,.09), transparent 30%),
        var(--bg);
    font-family: 'DM Sans', sans-serif;
    color: var(--text);
}

.block-container {
    max-width: 1500px;
    padding: 2rem 3rem 3rem;
}

#MainMenu, footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #0B1321;
    border-right: 1px solid rgba(137,166,205,.13);
}

[data-testid="stSidebar"] > div:first-child {
    padding: 1.6rem 1rem;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text) !important;
}

p, label {
    color: #C0CCDC;
}

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 7px 4px 20px;
}

.brand-icon {
    width: 42px;
    height: 42px;
    border-radius: 13px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg,#397EFF,#27CBD4);
    color: white;
    font-size: 23px;
    box-shadow: 0 5px 25px rgba(55,135,255,.25);
}

.brand-name {
    font-family: 'Space Grotesk',sans-serif;
    font-weight: 700;
    font-size: 19px;
    color: #F5F8FF;
}

.brand-sub {
    color: #71849E;
    font-size: 9px;
    letter-spacing: 2px;
    margin-top: 2px;
}

.sidebar-status {
    border: 1px solid var(--border);
    background: linear-gradient(135deg,#14243A,#101C2C);
    border-radius: 13px;
    padding: 15px;
    margin-top: 20px;
}

.sidebar-status-title {
    color: #42D6A4;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
}

.sidebar-status-text {
    color: #8EA2BC;
    font-size: 11px;
    margin-top: 8px;
    line-height: 1.8;
}

.hero {
    position: relative;
    overflow: hidden;
    padding: 34px 38px;
    border-radius: 22px;
    border: 1px solid rgba(105,169,239,.24);
    background:
        radial-gradient(circle at 85% 15%,rgba(52,194,215,.19),transparent 30%),
        linear-gradient(115deg,#142A49,#12324A 58%,#10283A);
    box-shadow: 0 18px 55px rgba(0,0,0,.22);
    margin-bottom: 27px;
}

.hero:after {
    content: "◈";
    position: absolute;
    right: 45px;
    top: -37px;
    font-size: 185px;
    color: rgba(102,175,255,.08);
}

.eyebrow {
    font-size: 10px;
    color: #69C9E9;
    letter-spacing: 2.7px;
    font-weight: 800;
    margin-bottom: 13px;
}

.hero-title {
    font-family: 'Space Grotesk',sans-serif;
    font-size: 34px;
    line-height: 1.2;
    font-weight: 700;
    color: #F4F8FF;
    max-width: 780px;
}

.hero-description {
    font-size: 14px;
    color: #B4C8DF;
    line-height: 1.7;
    margin-top: 12px;
    max-width: 690px;
}

.hero-tag {
    display: inline-block;
    margin-top: 19px;
    padding: 7px 12px;
    border-radius: 30px;
    border: 1px solid rgba(111,202,230,.28);
    color: #91D8EB;
    background: rgba(30,128,165,.12);
    font-size: 10px;
    letter-spacing: 1px;
    font-weight: 700;
}

.section-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: 28px 0 15px;
}

.section-title {
    font-family: 'Space Grotesk',sans-serif;
    font-size: 19px;
    font-weight: 700;
    color: #EDF3FC;
}

.section-caption {
    color: #7489A4;
    font-size: 11px;
}

.kpi-card {
    position: relative;
    overflow: hidden;
    background: linear-gradient(145deg,#142137,#101827);
    border: 1px solid rgba(137,166,205,.17);
    border-radius: 17px;
    padding: 19px;
    min-height: 145px;
    box-shadow: 0 10px 30px rgba(0,0,0,.12);
}

.kpi-card:after {
    content: "";
    position: absolute;
    right: -35px;
    top: -40px;
    width: 100px;
    height: 100px;
    border-radius: 50%;
    background: rgba(73,135,255,.08);
    filter: blur(15px);
}

.kpi-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.kpi-icon {
    width: 35px;
    height: 35px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 11px;
    background: rgba(74,137,255,.14);
    color: #75A9FF;
    font-size: 17px;
}

.kpi-label {
    color: #8FA2BC;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.1px;
    margin-top: 15px;
}

.kpi-value {
    color: #F3F7FD;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 27px;
    font-weight: 700;
    margin-top: 3px;
}

.kpi-note {
    color: #55C9D5;
    font-size: 10px;
    margin-top: 4px;
}

.panel-heading {
    font-family: 'Space Grotesk',sans-serif;
    font-size: 15px;
    font-weight: 700;
    color: #EAF1FC;
}

.panel-caption {
    font-size: 11px;
    color: #8194AE;
    margin-top: 5px;
}

.insight {
    border: 1px solid rgba(56,193,208,.22);
    background: linear-gradient(110deg,rgba(25,100,124,.18),rgba(18,39,60,.65));
    border-radius: 16px;
    padding: 19px 22px;
    margin: 17px 0;
}

.insight-label {
    color: #52D1DC;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.6px;
}

.insight-text {
    color: #D3DFED;
    font-size: 13px;
    line-height: 1.7;
    margin-top: 8px;
}

.result-positive {
    background: linear-gradient(120deg,rgba(20,103,83,.35),rgba(17,49,61,.85));
    border: 1px solid rgba(66,214,164,.35);
    border-radius: 18px;
    padding: 24px;
}

.result-negative {
    background: linear-gradient(120deg,rgba(36,63,96,.4),rgba(17,36,57,.85));
    border: 1px solid rgba(100,155,220,.3);
    border-radius: 18px;
    padding: 24px;
}

.result-label {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.7px;
    color: #75CFE0;
}

.result-title {
    font-family: 'Space Grotesk',sans-serif;
    font-size: 25px;
    font-weight: 700;
    margin-top: 11px;
    color: #F2F7FD;
}

.result-description {
    font-size: 12px;
    color: #AFC2D7;
    margin-top: 8px;
    line-height: 1.6;
}

div.stButton > button,
div.stFormSubmitButton > button {
    border: 0;
    border-radius: 11px;
    min-height: 45px;
    color: white;
    font-weight: 700;
    background: linear-gradient(100deg,#397EFF,#24BFCB);
    box-shadow: 0 5px 22px rgba(50,125,255,.19);
    transition: all .2s ease;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    border: 0;
    color: white;
    background: linear-gradient(100deg,#5794FF,#35D5DF);
    box-shadow: 0 7px 26px rgba(50,150,255,.28);
}

[data-testid="stMetric"] {
    background: #142238;
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 15px;
}

[data-testid="stMetricLabel"] {
    color: #9CB0C9 !important;
}

[data-testid="stMetricValue"] {
    color: #F3F7FD !important;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background: #142238;
    border-color: #30445E;
    border-radius: 9px;
}

[data-testid="stExpander"] {
    background: #111E31;
    border: 1px solid var(--border);
    border-radius: 12px;
}

hr {
    border-color: rgba(137,166,205,.14);
}

.footer {
    border-top: 1px solid rgba(137,166,205,.12);
    text-align: center;
    color: #657A95;
    font-size: 10px;
    letter-spacing: 1.2px;
    padding: 24px 5px 5px;
    margin-top: 30px;
}

/* PREMIUM MODEL BENCHMARK TABLE */

.benchmark-wrap {
    width: 100%;
    overflow-x: auto;
    border-radius: 15px;
    border: 1px solid rgba(137,166,205,.16);
    background: #101B2B;
}

.benchmark-table {
    width: 100%;
    min-width: 760px;
    border-collapse: separate;
    border-spacing: 0;
    font-family: 'DM Sans', sans-serif;
}

.benchmark-table th {
    background: #172943;
    color: #69CFE3;
    padding: 17px 14px;
    text-align: center;
    font-size: 11px;
    letter-spacing: 1px;
    font-weight: 800;
    border-bottom: 1px solid rgba(105,207,227,.2);
    white-space: nowrap;
}

.benchmark-table td {
    padding: 17px 14px;
    text-align: center;
    font-size: 13px;
    color: #C8D5E7;
    border-bottom: 1px solid rgba(137,166,205,.10);
    background: #101B2B;
    white-space: nowrap;
}

.benchmark-table tr:nth-child(even) td {
    background: #142238;
}

.benchmark-table tr:last-child td {
    border-bottom: none;
}

.benchmark-table .model-name {
    text-align: left;
    font-weight: 700;
    color: #EAF2FF;
    white-space: nowrap;
}

.benchmark-table .best-row td {
    background: rgba(35,139,139,.13);
    border-top: 1px solid rgba(53,213,223,.18);
    border-bottom: 1px solid rgba(53,213,223,.18);
}

.benchmark-table .best-row .model-name {
    color: #55D6D9;
}

.benchmark-table .best-value {
    color: #55D6A4;
    font-weight: 800;
}

.benchmark-table .metric-value {
    font-variant-numeric: tabular-nums;
    font-weight: 600;
}

.benchmark-tag {
    display: inline-block;
    margin-left: 7px;
    font-size: 8px;
    font-weight: 800;
    letter-spacing: .8px;
    color: #51D9C0;
    background: rgba(66,214,164,.10);
    border: 1px solid rgba(66,214,164,.2);
    border-radius: 20px;
    padding: 4px 7px;
    vertical-align: middle;
}

.benchmark-note {
    color: #8297B2;
    font-size: 11px;
    margin-top: 13px;
    padding: 0 3px;
}

/* CUSTOM SUBMITTED SESSION TABLE */

.session-table-wrap {
    width: 100%;
    overflow-x: auto;
    border: 1px solid rgba(137,166,205,.16);
    border-radius: 13px;
    background: #101B2B;
}

.session-table {
    width: 100%;
    min-width: 900px;
    border-collapse: collapse;
    font-family: 'DM Sans', sans-serif;
}

.session-table th {
    background: #172943;
    color: #69CFE3;
    text-align: left;
    padding: 13px 15px;
    font-size: 10px;
    letter-spacing: .8px;
    white-space: nowrap;
}

.session-table td {
    color: #E0E9F5;
    padding: 13px 15px;
    font-size: 12px;
    border-top: 1px solid rgba(137,166,205,.10);
    white-space: nowrap;
    font-variant-numeric: tabular-nums;
}

.session-table td:first-child {
    color: #7FAFFF;
    font-weight: 700;
}

@media (max-width: 900px) {
    .block-container {
        padding: 1.2rem 1rem 2rem;
    }

    .hero {
        padding: 25px 22px;
    }

    .hero-title {
        font-size: 27px;
    }

    .hero:after {
        right: 5px;
        font-size: 125px;
    }

    .section-title {
        font-size: 17px;
    }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. MODEL LOADING
# =========================================================

@st.cache_resource
def load_model():
    return joblib.load("models/random_forest_model.pkl")


try:
    model = load_model()
except Exception as error:
    st.error("Unable to load the trained Random Forest model.")
    st.exception(error)
    st.stop()


# =========================================================
# 4. CHART STYLING
# =========================================================

COLORS = {
    "blue": "#568BFF",
    "cyan": "#35D5DF",
    "green": "#42D6A4",
    "purple": "#A78BFA",
    "orange": "#F5A65B",
    "red": "#F47B86"
}


def apply_chart_style(fig, height=330):
    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="DM Sans, sans-serif",
            color="#AFC0D5",
            size=11
        ),
        margin=dict(l=15, r=20, t=48, b=35),
        hoverlabel=dict(
            bgcolor="#17263A",
            bordercolor="#568BFF",
            font=dict(color="#FFFFFF")
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#C5D2E3", size=10)
        )
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        linecolor="rgba(137,166,205,.12)"
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="rgba(137,166,205,.10)",
        zeroline=False
    )

    return fig


# =========================================================
# 5. REUSABLE UI COMPONENTS
# =========================================================

def render_hero(title, description, eyebrow, tag):
    st.markdown(f"""
    <div class="hero">
        <div class="eyebrow">{title and eyebrow}</div>
        <div class="hero-title">{title}</div>
        <div class="hero-description">{description}</div>
        <div class="hero-tag">{tag}</div>
    </div>
    """, unsafe_allow_html=True)


def render_section(title, caption=""):
    st.markdown(f"""
    <div class="section-row">
        <div class="section-title">{title}</div>
        <div class="section-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)


def render_kpi(icon, label, value, note):
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top">
            <div class="kpi-icon">{icon}</div>
        </div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def render_panel_heading(title, caption):
    st.markdown(f"""
    <div style="padding:2px 2px 8px;">
        <div class="panel-heading">{title}</div>
        <div class="panel-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)


def render_footer():
    st.markdown("""
    <div class="footer">
        E-COMMERCE BEHAVIOUR INTELLIGENCE & PURCHASE PREDICTION
        <br><br>
        ADVANCED DATA SCIENCE PROJECT · POWERED BY MACHINE LEARNING
    </div>
    """, unsafe_allow_html=True)


def render_session_table(data):
    """Render submitted prediction features as a styled HTML table."""
    if data is None or data.empty:
        st.info("No session features to display.")
        return

    headers = "".join(
        f"<th>{html_lib.escape(str(column).replace('_', ' '))}</th>"
        for column in data.columns
    )

    body_rows = []
    for row_number, (_, row) in enumerate(data.iterrows(), start=1):
        cells = [f"<td>{row_number}</td>"]

        for value in row:
            if pd.isna(value):
                display_value = "—"
            elif isinstance(value, float):
                display_value = f"{value:,.3f}"
            else:
                display_value = str(value)

            cells.append(
                f"<td>{html_lib.escape(display_value)}</td>"
            )

        body_rows.append("<tr>" + "".join(cells) + "</tr>")

    table_html = f"""
    <div class="session-table-wrap">
        <table class="session-table">
            <thead>
                <tr><th>#</th>{headers}</tr>
            </thead>
            <tbody>
                {''.join(body_rows)}
            </tbody>
        </table>
    </div>
    """

    st.markdown(table_html, unsafe_allow_html=True)


# =========================================================
# 6. NAVIGATION CALLBACK
# =========================================================

def go_to_predictor():
    st.session_state["navigation"] = "Purchase Predictor"


# =========================================================
# 7. SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <div class="brand-icon">◈</div>
        <div>
            <div class="brand-name">NEXUS</div>
            <div class="brand-sub">COMMERCE INTELLIGENCE</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <div style="color:#71849E;font-size:10px;
    font-weight:800;letter-spacing:1.5px;margin:12px 0;">
        WORKSPACE
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Purchase Predictor",
            "Model Analytics"
        ],
        key="navigation",
        label_visibility="collapsed"
    )

    st.markdown("""
    <div class="sidebar-status">
        <div class="sidebar-status-title">● SYSTEM ONLINE</div>
        <div class="sidebar-status-text">
            Random Forest Classifier<br>
            20 Predictive Features<br>
            Trained Pipeline Loaded
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div style="color:#667D98;font-size:10px;line-height:1.9;">
        ADVANCED DATA SCIENCE PROJECT<br>
        PYTHON · SCIKIT-LEARN · STREAMLIT
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# 8. OVERVIEW DASHBOARD
# =========================================================

if page == "Overview":

    render_hero(
        "Understand Behaviour. Predict Intent.",
        "An intelligent analytics platform that transforms "
        "e-commerce browsing sessions into actionable behavioural "
        "insights and purchase predictions.",
        "ECOMMERCE ANALYTICS / 01",
        "LIVE PREDICTIVE INTELLIGENCE"
    )

    render_section(
        "Platform Overview",
        "Dataset and model snapshot"
    )

    columns = st.columns(4)

    kpis = [
        ("◉", "TOTAL SESSIONS", "12,330", "Dataset observations"),
        ("▦", "MODEL FEATURES", "20", "Predictive variables"),
        ("◈", "SELECTED MODEL", "Random Forest", "Final classifier"),
        ("↗", "TEST ACCURACY", "71.78%", "Held-out test set")
    ]

    for col, values in zip(columns, kpis):
        with col:
            render_kpi(*values)

    render_section(
        "Behavioural Intelligence",
        "Insights discovered through unsupervised learning"
    )

    left, right = st.columns(2)

    # CLUSTER DISTRIBUTION

    with left:

        with st.container(border=True):

            render_panel_heading(
                "Session Segmentation",
                "Distribution of browsing sessions across two clusters"
            )

            fig = go.Figure()

            fig.add_trace(go.Pie(
                labels=["Lower Engagement", "Higher Engagement"],
                values=[10810, 1520],
                hole=0.73,
                sort=False,
                marker=dict(
                    colors=[COLORS["blue"], COLORS["cyan"]],
                    line=dict(color="#101827", width=5)
                ),
                textinfo="none",
                hovertemplate=(
                    "<b>%{label}</b><br>"
                    "Sessions: %{value:,}<br>"
                    "Share: %{percent}<extra></extra>"
                )
            ))

            fig.add_annotation(
                text=(
                    "<b>12.3K</b><br>"
                    "<span style='font-size:10px'>SESSIONS</span>"
                ),
                x=0.5,
                y=0.5,
                showarrow=False,
                font=dict(size=20, color="#F2F6FC")
            )

            apply_chart_style(fig, 290)

            fig.update_layout(
                showlegend=True,
                legend=dict(
                    orientation="h",
                    y=-0.08,
                    x=0.5,
                    xanchor="center",
                    font=dict(size=10)
                ),
                margin=dict(l=5, r=5, t=5, b=40)
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

            st.caption(
                "87.67% of sessions belong to Cluster 0; "
                "12.33% belong to Cluster 1."
            )

    # PURCHASE RATE

    with right:

        with st.container(border=True):

            render_panel_heading(
                "Purchase Conversion",
                "Purchase rate across behavioural segments"
            )

            fig = go.Figure()

            fig.add_trace(go.Bar(
                x=["Cluster 0", "Cluster 1"],
                y=[13.57, 29.01],
                marker=dict(
                    color=[COLORS["blue"], COLORS["cyan"]],
                    line=dict(width=0)
                ),
                text=["13.57%", "29.01%"],
                textposition="outside",
                textfont=dict(color="#E9F2FC", size=14),
                hovertemplate=(
                    "<b>%{x}</b><br>"
                    "Purchase rate: %{y:.2f}%<extra></extra>"
                )
            ))

            apply_chart_style(fig, 290)

            fig.update_layout(
                showlegend=False,
                yaxis=dict(
                    title="Purchase Rate (%)",
                    range=[0, 36],
                    ticksuffix="%",
                    dtick=10
                ),
                xaxis=dict(title="")
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

            st.caption(
                "Cluster 1 has a higher observed purchase rate "
                "than Cluster 0."
            )

    st.markdown("""
    <div class="insight">
        <div class="insight-label">✦ KEY BUSINESS INSIGHT</div>
        <div class="insight-text">
            Higher-engagement sessions recorded a 29.01% purchase rate,
            compared with 13.57% for lower-engagement sessions.
            This indicates an association between browsing engagement
            and purchase behaviour, not causation.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # MODEL PERFORMANCE

    render_section(
        "Predictive Performance",
        "Five-fold cross-validation comparison"
    )

    with st.container(border=True):

        render_panel_heading(
            "Model Benchmark",
            "Compare the performance of all three classification models"
        )

        model_names = [
            "Logistic Regression",
            "Decision Tree",
            "Random Forest"
        ]

        metric_values = {
            "Accuracy": [0.6468, 0.6316, 0.7256],
            "Precision": [0.2694, 0.2575, 0.3146],
            "Recall": [0.7496, 0.7287, 0.6553],
            "F1-Score": [0.3964, 0.3798, 0.4250],
            "ROC-AUC": [0.7526, 0.7239, 0.7825]
        }

        metric_palette = [
            COLORS["blue"],
            COLORS["purple"],
            COLORS["orange"],
            COLORS["cyan"],
            COLORS["green"]
        ]

        fig = go.Figure()

        for (metric, values), color in zip(
            metric_values.items(),
            metric_palette
        ):

            fig.add_trace(go.Bar(
                name=metric,
                x=model_names,
                y=values,
                marker_color=color,
                hovertemplate=(
                    "<b>%{x}</b><br>" +
                    metric + ": %{y:.4f}<extra></extra>"
                )
            ))

        fig.update_layout(
            barmode="group",
            yaxis=dict(
                title="Metric Score",
                range=[0, 0.9],
                dtick=0.2
            ),
            xaxis=dict(title=""),
            legend=dict(
                orientation="h",
                y=1.15,
                x=0.5,
                xanchor="center"
            ),
            hovermode="x unified"
        )

        apply_chart_style(fig, 390)

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    st.markdown("""
    <div class="insight">
        <div class="insight-label">MODEL HIGHLIGHT</div>
        <div class="insight-text">
            Random Forest achieved the strongest cross-validation
            F1-score (0.4250) and ROC-AUC (0.7825) among the evaluated
            models. Logistic Regression achieved higher recall (0.7496).
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.button(
        "Open Purchase Predictor  →",
        on_click=go_to_predictor,
        use_container_width=True
    )


# =========================================================
# 9. PURCHASE PREDICTOR
# =========================================================

elif page == "Purchase Predictor":

    render_hero(
        "Purchase Intention Predictor",
        "Configure a browsing session and estimate its likelihood "
        "of resulting in a purchase using the trained Random Forest model.",
        "PREDICTIVE WORKSPACE / 02",
        "RANDOM FOREST INFERENCE"
    )

    render_section(
        "Configure Session",
        "Enter the browsing behaviour details"
    )

    with st.form("prediction_form"):

        left, right = st.columns(2)

        with left:

            with st.container(border=True):

                render_panel_heading(
                    "01 · Page Activity",
                    "Browsing frequency and time spent"
                )

                administrative = st.number_input(
                    "Administrative Pages",
                    min_value=0,
                    value=3
                )

                administrative_duration = st.number_input(
                    "Administrative Duration (seconds)",
                    min_value=0.0,
                    value=100.0
                )

                informational = st.number_input(
                    "Informational Pages",
                    min_value=0,
                    value=1
                )

                informational_duration = st.number_input(
                    "Informational Duration (seconds)",
                    min_value=0.0,
                    value=50.0
                )

                product_related = st.number_input(
                    "Product-Related Pages",
                    min_value=0,
                    value=30
                )

                product_related_duration = st.number_input(
                    "Product-Related Duration (seconds)",
                    min_value=0.0,
                    value=1200.0
                )

            with st.container(border=True):

                render_panel_heading(
                    "02 · Browsing Behaviour",
                    "Session quality and navigation indicators"
                )

                bounce_rates = st.number_input(
                    "Bounce Rate",
                    min_value=0.0,
                    max_value=1.0,
                    value=0.01,
                    format="%.3f"
                )

                exit_rates = st.number_input(
                    "Exit Rate",
                    min_value=0.0,
                    max_value=1.0,
                    value=0.02,
                    format="%.3f"
                )

                special_day = st.slider(
                    "Special Day",
                    0.0,
                    1.0,
                    0.0,
                    0.1
                )

        with right:

            with st.container(border=True):

                render_panel_heading(
                    "03 · Visitor Profile",
                    "Visitor classification and session timing"
                )

                month = st.selectbox(
                    "Month",
                    [
                        "Feb", "Mar", "May", "June", "Jul",
                        "Aug", "Sep", "Oct", "Nov", "Dec"
                    ]
                )

                visitor_type = st.selectbox(
                    "Visitor Type",
                    [
                        "Returning_Visitor",
                        "New_Visitor",
                        "Other"
                    ]
                )

                weekend = st.selectbox(
                    "Weekend",
                    [False, True],
                    format_func=lambda x: "Yes" if x else "No"
                )

            with st.container(border=True):

                render_panel_heading(
                    "04 · Technical Context",
                    "Device, browser and traffic information"
                )

                operating_systems = st.selectbox(
                    "Operating System",
                    list(range(1, 9))
                )

                browser = st.selectbox(
                    "Browser",
                    list(range(1, 14))
                )

                region = st.selectbox(
                    "Region",
                    list(range(1, 10))
                )

                traffic_type = st.selectbox(
                    "Traffic Type",
                    list(range(1, 21))
                )

        st.markdown("<br>", unsafe_allow_html=True)

        submitted = st.form_submit_button(
            "✦ Generate Purchase Prediction",
            use_container_width=True
        )

    if submitted:

        total_pages = (
            administrative +
            informational +
            product_related
        )

        total_duration = (
            administrative_duration +
            informational_duration +
            product_related_duration
        )

        average_time = (
            total_duration / total_pages
            if total_pages > 0
            else None
        )

        input_data = pd.DataFrame([{
            "Administrative": administrative,
            "Administrative_Duration": administrative_duration,
            "Informational": informational,
            "Informational_Duration": informational_duration,
            "ProductRelated": product_related,
            "ProductRelated_Duration": product_related_duration,
            "BounceRates": bounce_rates,
            "ExitRates": exit_rates,
            "SpecialDay": special_day,
            "TotalPagesVisited": total_pages,
            "TotalBrowsingDuration": total_duration,
            "AverageTimePerPage": average_time,
            "NoPagesVisited": int(total_pages == 0),
            "Month": month,
            "OperatingSystems": operating_systems,
            "Browser": browser,
            "Region": region,
            "TrafficType": traffic_type,
            "VisitorType": visitor_type,
            "Weekend": weekend
        }])

        try:

            prediction = model.predict(input_data)[0]
            probabilities = model.predict_proba(input_data)[0]
            probability = float(probabilities[1])

            st.divider()

            render_section(
                "Prediction Results",
                "Model inference completed"
            )

            left, right = st.columns([1.3, 0.9])

            with left:

                if prediction == 1:

                    st.markdown("""
                    <div class="result-positive">
                        <div class="result-label">PREDICTION OUTCOME</div>
                        <div class="result-title">✦ Purchase Predicted</div>
                        <div class="result-description">
                            The model classified this session as a
                            potential purchasing session.
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                else:

                    st.markdown("""
                    <div class="result-negative">
                        <div class="result-label">PREDICTION OUTCOME</div>
                        <div class="result-title">◈ No Purchase Predicted</div>
                        <div class="result-description">
                            The model classified this session as a
                            non-purchasing session.
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

            with right:

                with st.container(border=True):

                    render_panel_heading(
                        "Purchase Probability",
                        "Estimated probability for this session"
                    )

                    st.markdown(
                        f"""
                        <div style="
                            font-family:'Space Grotesk',sans-serif;
                            font-size:37px;
                            font-weight:700;
                            color:#F2F7FF;
                            margin:15px 0 8px;">
                            {probability * 100:.2f}%
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.progress(probability)

                    st.caption(
                        "Estimated probability, not a guarantee "
                        "of an actual purchase."
                    )

            with st.expander("View submitted session features"):

                render_session_table(input_data)

        except Exception as error:

            st.error("Prediction could not be generated.")
            st.exception(error)


# =========================================================
# 10. MODEL ANALYTICS
# =========================================================

elif page == "Model Analytics":

    render_hero(
        "Model Performance & Insights",
        "Explore classification performance, feature importance "
        "and the evaluation results of the predictive models.",
        "MODEL INTELLIGENCE / 03",
        "EVALUATION & INTERPRETABILITY"
    )

    render_section(
        "Performance Snapshot",
        "Random Forest evaluation"
    )

    a, b, c = st.columns(3)

    with a:
        render_kpi(
            "↗",
            "TEST ACCURACY",
            "71.78%",
            "Held-out test set"
        )

    with b:
        render_kpi(
            "◈",
            "CV F1-SCORE",
            "0.4250",
            "Five-fold validation"
        )

    with c:
        render_kpi(
            "◎",
            "CV ROC-AUC",
            "0.7825",
            "Five-fold validation"
        )

    render_section(
        "Model Benchmark",
        "Cross-validation comparison"
    )

    comparison = pd.DataFrame({
        "Accuracy": [0.6468, 0.6316, 0.7256],
        "Precision": [0.2694, 0.2575, 0.3146],
        "Recall": [0.7496, 0.7287, 0.6553],
        "F1-Score": [0.3964, 0.3798, 0.4250],
        "ROC-AUC": [0.7526, 0.7239, 0.7825]
    }, index=[
        "Logistic Regression",
        "Decision Tree",
        "Random Forest"
    ])

    with st.container(border=True):

        render_panel_heading(
            "Model Benchmark",
            "Compare the performance of all three classification models"
        )

        metric_columns = [
            "Accuracy",
            "Precision",
            "Recall",
            "F1-Score",
            "ROC-AUC"
        ]

        rows_html = ""

        for model_name, row in comparison.iterrows():

            is_best = model_name == "Random Forest"

            row_class = "best-row" if is_best else ""

            display_name = (
                html_lib.escape(model_name) +
                (
                    ' <span class="benchmark-tag">TOP MODEL</span>'
                    if is_best else ""
                )
            )

            rows_html += f"""
            <tr class="{row_class}">
                <td class="model-name">{display_name}</td>
            """

            for metric in metric_columns:

                value = row[metric]

                best_value = (
                    (is_best and metric in [
                        "Accuracy",
                        "Precision",
                        "F1-Score",
                        "ROC-AUC"
                    ])
                    or
                    (model_name == "Logistic Regression"
                     and metric == "Recall")
                )

                value_class = (
                    "best-value" if best_value else "metric-value"
                )

                rows_html += f"""
                <td class="{value_class}">{value:.4f}</td>
                """

            rows_html += "</tr>"

        header_html = "".join(
            f"<th>{metric.upper()}</th>"
            for metric in metric_columns
        )

        table_html = f"""
        <html>
        <head>
            <style>
                body {
                    margin: 0;
                    padding: 0;
                    background: transparent;
                    font-family: 'DM Sans', sans-serif;
                }

                .benchmark-wrap {
                    width: 100%;
                    overflow-x: auto;
                    border-radius: 15px;
                    border: 1px solid rgba(137,166,205,.16);
                    background: #101B2B;
                }

                .benchmark-table {
                    width: 100%;
                    min-width: 760px;
                    border-collapse: separate;
                    border-spacing: 0;
                    font-family: 'DM Sans', sans-serif;
                }

                .benchmark-table th {
                    background: #172943;
                    color: #69CFE3;
                    padding: 17px 14px;
                    text-align: center;
                    font-size: 11px;
                    letter-spacing: 1px;
                    font-weight: 800;
                    border-bottom: 1px solid rgba(105,207,227,.2);
                    white-space: nowrap;
                }

                .benchmark-table td {
                    padding: 17px 14px;
                    text-align: center;
                    font-size: 13px;
                    color: #C8D5E7;
                    border-bottom: 1px solid rgba(137,166,205,.10);
                    background: #101B2B;
                    white-space: nowrap;
                }

                .benchmark-table tr:nth-child(even) td {
                    background: #142238;
                }

                .benchmark-table tr:last-child td {
                    border-bottom: none;
                }

                .benchmark-table .model-name {
                    text-align: left;
                    font-weight: 700;
                    color: #EAF2FF;
                    white-space: nowrap;
                }

                .benchmark-table .best-row td {
                    background: rgba(35,139,139,.13);
                    border-top: 1px solid rgba(53,213,223,.18);
                    border-bottom: 1px solid rgba(53,213,223,.18);
                }

                .benchmark-table .best-row .model-name {
                    color: #55D6D9;
                }

                .benchmark-table .best-value {
                    color: #55D6A4;
                    font-weight: 800;
                }

                .benchmark-table .metric-value {
                    font-variant-numeric: tabular-nums;
                    font-weight: 600;
                }

                .benchmark-tag {
                    display: inline-block;
                    margin-left: 7px;
                    font-size: 8px;
                    font-weight: 800;
                    letter-spacing: .8px;
                    color: #51D9C0;
                    background: rgba(66,214,164,.10);
                    border: 1px solid rgba(66,214,164,.2);
                    border-radius: 20px;
                    padding: 4px 7px;
                    vertical-align: middle;
                }

                .benchmark-note {
                    color: #8297B2;
                    font-size: 11px;
                    margin-top: 13px;
                    padding: 0 3px;
                }
            </style>
        </head>
        <body>
            <div class="benchmark-wrap">
                <table class="benchmark-table">
                    <thead>
                        <tr>
                            <th style="text-align:left;">MODEL</th>
                            {header_html}
                        </tr>
                    </thead>
                    <tbody>
                        {rows_html}
                    </tbody>
                </table>
            </div>

            <div class="benchmark-note">
                ✦ Random Forest leads in accuracy, precision, F1-score
                and ROC-AUC. Logistic Regression achieves the highest recall.
                Values represent five-fold cross-validation averages.
            </div>
        </body>
        </html>
        """

        # Render the complete HTML document in an isolated component.
        # Include CSS inside the component because parent Streamlit CSS
        # does not automatically cascade into its iframe.
        components.html(
            table_html,
            height=220,
            scrolling=True
        )

    # FEATURE IMPORTANCE

    render_section(
        "Feature Importance",
        "Permutation importance · Mean decrease in F1-score"
    )

    importance = pd.DataFrame({
        "Feature": [
            "ExitRates",
            "Month",
            "ProductRelated_Duration",
            "TotalBrowsingDuration",
            "BounceRates",
            "VisitorType",
            "AverageTimePerPage",
            "ProductRelated",
            "TrafficType",
            "SpecialDay"
        ],
        "Importance": [
            0.05182,
            0.03720,
            0.02165,
            0.01564,
            0.01519,
            0.01253,
            0.00730,
            0.00552,
            0.00410,
            0.00376
        ]
    }).sort_values("Importance", ascending=True)

    with st.container(border=True):

        render_panel_heading(
            "Top Predictive Features",
            "Features ranked by permutation importance"
        )

        fig = go.Figure()

        fig.add_trace(go.Bar(
            x=importance["Importance"],
            y=importance["Feature"],
            orientation="h",
            marker=dict(
                color=importance["Importance"],
                colorscale=[
                    [0, "#285D8F"],
                    [0.5, "#397FE0"],
                    [1, "#35D5DF"]
                ],
                line=dict(width=0)
            ),
            text=[
                f"{v:.4f}" for v in importance["Importance"]
            ],
            textposition="outside",
            hovertemplate=(
                "<b>%{y}</b><br>"
                "Importance: %{x:.5f}<extra></extra>"
            )
        ))

        apply_chart_style(fig, 420)

        fig.update_layout(
            xaxis_title="Mean Decrease in F1-Score",
            yaxis_title="",
            margin=dict(l=20, r=65, t=15, b=45)
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    st.markdown("""
    <div class="insight">
        <div class="insight-label">FEATURE IMPORTANCE INSIGHT</div>
        <div class="insight-text">
            ExitRates and Month were the strongest features in the
            permutation importance analysis. Permutation importance
            measures how model performance changes when a feature's
            values are shuffled; it does not establish causation.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # PROJECT METHODOLOGY

    render_section(
        "Project Methodology",
        "End-to-end data science lifecycle"
    )

    methodology = [
        (
            "01",
            "Data Preparation",
            "Data inspection, cleaning, missing-value handling, "
            "feature engineering and preprocessing."
        ),
        (
            "02",
            "Exploratory Data Analysis",
            "Behavioural patterns, statistical analysis, "
            "feature relationships and visual exploration."
        ),
        (
            "03",
            "Predictive Modelling",
            "Logistic Regression, Decision Tree, Random Forest "
            "and cross-validation."
        ),
        (
            "04",
            "Unsupervised Learning",
            "K-Means clustering and behavioural segmentation."
        ),
        (
            "05",
            "Deployment",
            "Interactive predictions using the saved "
            "preprocessing and classification pipeline."
        )
    ]

    for number, title, description in methodology:

        with st.container(border=True):

            st.markdown(
                f"""
                <div style="display:flex;gap:15px;align-items:flex-start;">
                    <div style="
                        color:#5D9BFF;
                        font-family:'Space Grotesk',sans-serif;
                        font-size:19px;
                        font-weight:700;">
                        {number}
                    </div>
                    <div>
                        <div style="
                            color:#EDF3FC;
                            font-weight:700;
                            font-size:14px;">
                            {title}
                        </div>
                        <div style="
                            color:#91A5BF;
                            font-size:12px;
                            line-height:1.7;
                            margin-top:5px;">
                            {description}
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )


# =========================================================
# 11. FOOTER
# =========================================================

render_footer()
