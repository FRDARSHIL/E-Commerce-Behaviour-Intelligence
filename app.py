import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="E-Commerce Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# DESIGN SYSTEM
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --bg: #080E1B;
    --surface: #101B2D;
    --surface2: #14243A;
    --border: #233751;
    --blue: #4388FF;
    --cyan: #28C5D7;
    --green: #34D399;
    --text: #F1F5F9;
    --muted: #8FA2BB;
}

.stApp {
    background:
        radial-gradient(ellipse at 75% 0%, #122847 0%, transparent 38%),
        var(--bg);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1450px;
    padding: 2.2rem 3rem 3rem;
}

[data-testid="stSidebar"] {
    background: #0D1728;
    border-right: 1px solid var(--border);
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text) !important;
}

p, label {
    color: #CBD5E1;
}

#MainMenu, footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.hero {
    background: linear-gradient(115deg, #142A49, #123B53 55%, #123448);
    border: 1px solid #28516E;
    border-radius: 22px;
    padding: 34px 36px;
    margin-bottom: 28px;
    box-shadow: 0 15px 45px rgba(0,0,0,.2);
}

.hero h1 {
    font-size: 35px !important;
    font-weight: 700 !important;
    margin-bottom: 10px !important;
}

.hero p {
    color: #BCD1E6;
    font-size: 15px;
    max-width: 720px;
    line-height: 1.7;
}

.eyebrow {
    color: #61C7F0;
    letter-spacing: 2.5px;
    font-size: 11px;
    font-weight: 800;
    margin-bottom: 12px;
}

.section-heading {
    font-size: 21px;
    font-weight: 700;
    margin: 28px 0 16px;
    color: #F1F5F9;
    font-family: 'Space Grotesk', sans-serif;
}

.kpi {
    background: linear-gradient(145deg, #14243A, #101B2D);
    border: 1px solid #263E5B;
    border-radius: 17px;
    padding: 21px;
    min-height: 137px;
}

.kpi-icon {
    font-size: 21px;
    margin-bottom: 12px;
}

.kpi-label {
    color: #91A5BF;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: .8px;
}

.kpi-value {
    color: #F8FAFC;
    font-size: 26px;
    font-weight: 800;
    margin-top: 5px;
    font-family: 'Space Grotesk', sans-serif;
}

.kpi-sub {
    color: #5BC5E9;
    font-size: 11px;
    margin-top: 5px;
}

.panel {
    background: linear-gradient(145deg, #111E31, #0F1A2B);
    border: 1px solid #253B56;
    border-radius: 18px;
    padding: 20px;
    margin-bottom: 18px;
}

.panel-title {
    font-family: 'Space Grotesk', sans-serif;
    color: #EAF2FC;
    font-size: 16px;
    font-weight: 700;
}

.panel-sub {
    color: #8196B0;
    font-size: 12px;
    margin-top: 5px;
}

.result-card {
    background: linear-gradient(120deg, #103D38, #123448);
    border: 1px solid #278B78;
    border-radius: 20px;
    padding: 28px;
    margin-top: 18px;
}

.result-card h2 {
    color: #70E6BC !important;
    font-size: 26px !important;
}

.result-negative {
    background: linear-gradient(120deg, #1B2A40, #17263A);
    border: 1px solid #49617C;
    border-radius: 20px;
    padding: 28px;
    margin-top: 18px;
}

.result-negative h2 {
    color: #C4D9F5 !important;
    font-size: 26px !important;
}

.result-label {
    color: #65C9E7;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 800;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(100deg, #347BFF, #16AFC7);
    color: white;
    border: none;
    border-radius: 11px;
    min-height: 47px;
    font-weight: 700;
    box-shadow: 0 5px 20px rgba(40,130,255,.2);
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: linear-gradient(100deg, #5291FF, #28C5D7);
    color: white;
    border: none;
}

[data-testid="stMetric"] {
    background: #14243A;
    border: 1px solid #29415D;
    border-radius: 14px;
    padding: 16px;
}

[data-testid="stMetricLabel"] {
    color: #A5B7CE !important;
}

[data-testid="stMetricValue"] {
    color: #F8FAFC !important;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background: #14243A;
    border-color: #304661;
    border-radius: 9px;
}

[data-testid="stExpander"] {
    background: #111E31;
    border: 1px solid #253B56;
    border-radius: 12px;
}

hr {
    border-color: #263B55;
}

.footer {
    color: #71859E;
    text-align: center;
    font-size: 11px;
    letter-spacing: 1px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# MODEL LOADING
# =====================================================

@st.cache_resource
def load_model():
    return joblib.load("models/random_forest_model.pkl")

try:
    model = load_model()
except Exception as error:
    st.error("Unable to load the trained model.")
    st.exception(error)
    st.stop()

# =====================================================
# PLOTLY THEME
# =====================================================

CHART_COLORS = {
    "blue": "#4388FF",
    "cyan": "#28C5D7",
    "purple": "#A78BFA",
    "green": "#34D399",
    "orange": "#F59E0B"
}

def chart_layout(fig, height=350):
    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="DM Sans, sans-serif",
            color="#B8C7DA",
            size=12
        ),
        margin=dict(l=25, r=25, t=75, b=45),
        hoverlabel=dict(
            bgcolor="#17263A",
            bordercolor="#4388FF",
            font=dict(color="#FFFFFF")
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1")
        )
    )
    return fig

# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

def navigate_to_prediction():
    st.session_state["page"] = "Purchase Predictor"

if "page" not in st.session_state:
    st.session_state["page"] = "Dashboard"

with st.sidebar:

    st.markdown("""
    <div style="padding:5px 0 18px;">
        <div style="font-size:27px;font-weight:800;color:#F1F5F9;">
            ◈ E-COMMERCE
        </div>
        <div style="font-size:10px;letter-spacing:2px;color:#56BCEB;">
            INTELLIGENCE PLATFORM
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.caption("WORKSPACE")

    page = st.radio(
        "Navigation",
        ["Dashboard", "Purchase Predictor", "Model Analytics"],
        key="page",
        label_visibility="collapsed"
    )

    st.divider()
    st.markdown("#### PROJECT STATUS")

    st.markdown("""
    <div style="background:#14243A;padding:15px;border-radius:12px;border:1px solid #29415D;">
        <div style="color:#34D399;font-size:12px;font-weight:700;">
            ● MODEL ONLINE
        </div>
        <div style="color:#A0B3CA;font-size:11px;margin-top:8px;">
            Random Forest Classifier
        </div>
        <div style="color:#A0B3CA;font-size:11px;">
            20 Predictive Features
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("ADVANCED DATA SCIENCE PROJECT")
    st.caption("Python · Scikit-learn · Streamlit")

# =====================================================
# REUSABLE UI COMPONENTS
# =====================================================

def hero(title, description, eyebrow):
    st.markdown(f"""
    <div class="hero">
        <div class="eyebrow">{eyebrow}</div>
        <h1>{title}</h1>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


def kpi(icon, label, value, sub):
    st.markdown(f"""
    <div class="kpi">
        <div class="kpi-icon">{icon}</div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-sub">{sub}</div>
    </div>
    """, unsafe_allow_html=True)


def panel_heading(title, subtitle):
    st.markdown(f"""
    <div class="panel">
        <div class="panel-title">{title}</div>
        <div class="panel-sub">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)

# =====================================================
# DASHBOARD PAGE
# =====================================================

if page == "Dashboard":

    hero(
        "E-Commerce Behaviour Intelligence",
        "Transform browsing-session data into behavioural insights "
        "and intelligent purchase predictions.",
        "DATA SCIENCE / PREDICTIVE ANALYTICS"
    )

    st.markdown(
        '<div class="section-heading">Platform Overview</div>',
        unsafe_allow_html=True
    )

    a, b, c, d = st.columns(4)

    with a:
        kpi("◉", "TOTAL SESSIONS", "12,330", "Dataset observations")

    with b:
        kpi("▦", "INPUT FEATURES", "20", "Predictive variables")

    with c:
        kpi("◈", "SELECTED MODEL", "Random Forest", "Final classifier")

    with d:
        kpi("↗", "TEST ACCURACY", "71.78%", "Held-out test set")

    # -------------------------------------------------
    # BEHAVIOURAL SEGMENTATION
    # -------------------------------------------------

    st.markdown(
        '<div class="section-heading">Behavioural Intelligence</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:

        panel_heading(
            "◈ Session Segmentation",
            "Distribution of sessions identified through K-Means"
        )

        cluster_fig = go.Figure()

        cluster_fig.add_trace(go.Bar(
            y=["Lower Engagement", "Higher Engagement"],
            x=[10810, 1520],
            orientation="h",
            marker=dict(
                color=[
                    CHART_COLORS["blue"],
                    CHART_COLORS["cyan"]
                ],
                line=dict(width=0)
            ),
            text=["10,810", "1,520"],
            textposition="outside",
            textfont=dict(color="#E2E8F0", size=13),
            hovertemplate=(
                "<b>%{y}</b><br>"
                "Sessions: %{x:,}<extra></extra>"
            )
        ))

        cluster_fig.update_layout(
            title=dict(
                text="Behavioural Segment Distribution",
                font=dict(size=16, color="#F1F5F9")
            ),
            xaxis=dict(
                title="Number of Sessions",
                showgrid=True,
                gridcolor="#263B55",
                zeroline=False
            ),
            yaxis=dict(
                title="",
                autorange="reversed"
            ),
            showlegend=False
        )

        chart_layout(cluster_fig, 350)

        st.plotly_chart(
            cluster_fig,
            use_container_width=True
        )

    with right:

        panel_heading(
            "◈ Purchase Conversion",
            "Observed purchase rates across behavioural groups"
        )

        conversion_fig = go.Figure()

        conversion_fig.add_trace(go.Bar(
            x=["Cluster 0", "Cluster 1"],
            y=[13.57, 29.01],
            marker=dict(
                color=[
                    CHART_COLORS["blue"],
                    CHART_COLORS["cyan"]
                ],
                line=dict(width=0)
            ),
            text=["13.57%", "29.01%"],
            textposition="outside",
            textfont=dict(color="#E2E8F0", size=14),
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Purchase Rate: %{y:.2f}%<extra></extra>"
            )
        ))

        conversion_fig.update_layout(
            title=dict(
                text="Purchase Rate Across Clusters",
                font=dict(size=16, color="#F1F5F9")
            ),
            yaxis=dict(
                title="Purchase Rate (%)",
                range=[0, 36],
                showgrid=True,
                gridcolor="#263B55",
                zeroline=False
            ),
            xaxis=dict(title="Behavioural Cluster"),
            showlegend=False
        )

        chart_layout(conversion_fig, 350)

        st.plotly_chart(
            conversion_fig,
            use_container_width=True
        )

    # -------------------------------------------------
    # MODEL COMPARISON
    # -------------------------------------------------

    st.markdown(
        '<div class="section-heading">Predictive Performance</div>',
        unsafe_allow_html=True
    )

    panel_heading(
        "◈ Machine Learning Model Comparison",
        "Stratified 5-Fold Cross-Validation Results"
    )

    models = [
        "Logistic Regression",
        "Decision Tree",
        "Random Forest"
    ]

    metrics = {
        "Accuracy": [0.6468, 0.6316, 0.7256],
        "Precision": [0.2694, 0.2575, 0.3146],
        "Recall": [0.7496, 0.7287, 0.6553],
        "F1-Score": [0.3964, 0.3798, 0.4250],
        "ROC-AUC": [0.7526, 0.7239, 0.7825]
    }

    metric_colors = {
        "Accuracy": CHART_COLORS["blue"],
        "Precision": CHART_COLORS["purple"],
        "Recall": CHART_COLORS["orange"],
        "F1-Score": CHART_COLORS["cyan"],
        "ROC-AUC": CHART_COLORS["green"]
    }

    model_fig = go.Figure()

    for metric, values in metrics.items():

        model_fig.add_trace(go.Bar(
            name=metric,
            x=models,
            y=values,
            marker_color=metric_colors[metric],
            text=[f"{v:.3f}" for v in values],
            textposition="outside",
            textfont=dict(size=10),
            hovertemplate=(
                "<b>%{x}</b><br>" +
                metric + ": %{y:.4f}<extra></extra>"
            )
        ))

    model_fig.update_layout(
        barmode="group",
        title=dict(
            text="Five-Fold Cross-Validation Performance",
            font=dict(size=18, color="#F1F5F9")
        ),
        yaxis=dict(
            title="Metric Score",
            range=[0, 1.12],
            showgrid=True,
            gridcolor="#263B55",
            zeroline=False
        ),
        xaxis=dict(title="Classification Models"),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="center",
            x=0.5
        ),
        hovermode="x unified"
    )

    chart_layout(model_fig, 460)

    st.plotly_chart(
        model_fig,
        use_container_width=True
    )

    st.markdown("""
    <div class="panel">
        <div class="panel-title">KEY BUSINESS INSIGHT</div>
        <p style="color:#B9C9DC;margin-top:12px;">
        Higher-engagement sessions demonstrated a 29.01% purchase rate,
        compared with 13.57% for lower-engagement sessions.
        This is an observed association, not evidence of causation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.button(
        "Launch Purchase Predictor  →",
        on_click=navigate_to_prediction,
        use_container_width=True
    )

# =====================================================
# PURCHASE PREDICTOR PAGE
# =====================================================

elif page == "Purchase Predictor":

    hero(
        "Purchase Intention Predictor",
        "Configure a browsing session and let the trained model "
        "estimate its purchase probability.",
        "MACHINE LEARNING / LIVE INFERENCE"
    )

    st.markdown(
        '<div class="section-heading">Session Configuration</div>',
        unsafe_allow_html=True
    )

    with st.form("prediction_form"):

        st.markdown("#### 01 — Administrative Activity")

        c1, c2 = st.columns(2)

        with c1:
            administrative = st.number_input(
                "Administrative Pages",
                min_value=0,
                value=3
            )

        with c2:
            administrative_duration = st.number_input(
                "Administrative Duration (seconds)",
                min_value=0.0,
                value=100.0
            )

        st.divider()
        st.markdown("#### 02 — Informational Activity")

        c1, c2 = st.columns(2)

        with c1:
            informational = st.number_input(
                "Informational Pages",
                min_value=0,
                value=1
            )

        with c2:
            informational_duration = st.number_input(
                "Informational Duration (seconds)",
                min_value=0.0,
                value=50.0
            )

        st.divider()
        st.markdown("#### 03 — Product Activity")

        c1, c2 = st.columns(2)

        with c1:
            product_related = st.number_input(
                "Product-Related Pages",
                min_value=0,
                value=30
            )

        with c2:
            product_related_duration = st.number_input(
                "Product-Related Duration (seconds)",
                min_value=0.0,
                value=1200.0
            )

        st.divider()
        st.markdown("#### 04 — Browsing Behaviour")

        c1, c2 = st.columns(2)

        with c1:
            bounce_rates = st.number_input(
                "Bounce Rate",
                min_value=0.0,
                max_value=1.0,
                value=0.01,
                format="%.3f"
            )

        with c2:
            exit_rates = st.number_input(
                "Exit Rate",
                min_value=0.0,
                max_value=1.0,
                value=0.02,
                format="%.3f"
            )

        special_day = st.slider(
            "Special Day",
            0.0, 1.0, 0.0, 0.1
        )

        st.divider()
        st.markdown("#### 05 — Visitor Information")

        c1, c2 = st.columns(2)

        with c1:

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

        with c2:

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

        submitted = st.form_submit_button(
            "✦ Generate Prediction",
            use_container_width=True
        )

    # -------------------------------------------------
    # PREDICTION LOGIC
    # -------------------------------------------------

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

            st.markdown(
                '<div class="section-heading">Prediction Analysis</div>',
                unsafe_allow_html=True
            )

            left, right = st.columns([1.4, 1])

            with left:

                if prediction == 1:

                    st.markdown("""
                    <div class="result-card">
                        <div class="result-label">PREDICTION OUTCOME</div>
                        <h2>✦ Purchase Predicted</h2>
                        <p>The model classified this session
                        as a potential purchasing session.</p>
                    </div>
                    """, unsafe_allow_html=True)

                else:

                    st.markdown("""
                    <div class="result-negative">
                        <div class="result-label">PREDICTION OUTCOME</div>
                        <h2>◈ No Purchase Predicted</h2>
                        <p>The model classified this session
                        as a non-purchasing session.</p>
                    </div>
                    """, unsafe_allow_html=True)

            with right:

                st.markdown("""
                <div class="panel">
                    <div class="panel-title">Purchase Probability</div>
                </div>
                """, unsafe_allow_html=True)

                st.metric(
                    "Estimated Probability",
                    f"{probability * 100:.2f}%"
                )

                st.progress(probability)

                st.caption(
                    "Model-estimated probability, "
                    "not a guarantee of an actual purchase."
                )

            with st.expander("View session feature details"):
                st.dataframe(
                    input_data,
                    use_container_width=True
                )

        except Exception as error:
            st.error("Prediction failed. Please check the input values.")
            st.exception(error)

# =====================================================
# MODEL ANALYTICS PAGE
# =====================================================

elif page == "Model Analytics":

    hero(
        "Model Performance & Analytics",
        "Explore the predictive performance and evaluation "
        "results of the machine learning models.",
        "MODEL EVALUATION / PERFORMANCE"
    )

    a, b, c = st.columns(3)

    with a:
        st.metric("Test Accuracy", "71.78%")

    with b:
        st.metric("CV F1-Score", "0.4250")

    with c:
        st.metric("CV ROC-AUC", "0.7825")

    st.markdown(
        '<div class="section-heading">Model Comparison</div>',
        unsafe_allow_html=True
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

    st.dataframe(
        comparison.style.format("{:.4f}"),
        use_container_width=True
    )

    st.markdown(
        '<div class="section-heading">Project Methodology</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="panel">
        <div class="panel-title">01 · Data Preparation</div>
        <p style="color:#9FB1C7;">
        Data inspection, cleaning, missing-value handling,
        feature engineering and preprocessing.
        </p>
        <hr>
        <div class="panel-title">02 · Exploratory Analysis</div>
        <p style="color:#9FB1C7;">
        Behavioural patterns, statistical analysis,
        feature relationships and visual exploration.
        </p>
        <hr>
        <div class="panel-title">03 · Predictive Modelling</div>
        <p style="color:#9FB1C7;">
        Logistic Regression, Decision Tree,
        Random Forest and cross-validation.
        </p>
        <hr>
        <div class="panel-title">04 · Unsupervised Learning</div>
        <p style="color:#9FB1C7;">
        K-Means clustering and behavioural segmentation.
        </p>
        <hr>
        <div class="panel-title">05 · Deployment</div>
        <p style="color:#9FB1C7;">
        Interactive predictions using the saved
        preprocessing and classification pipeline.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "Random Forest achieved the strongest overall "
        "cross-validation F1-score and ROC-AUC. "
        "Logistic Regression achieved higher recall."
    )

# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    E-COMMERCE BEHAVIOUR INTELLIGENCE & PURCHASE PREDICTION
    <br><br>
    ADVANCED DATA SCIENCE PROJECT · POWERED BY MACHINE LEARNING
</div>
""", unsafe_allow_html=True)
