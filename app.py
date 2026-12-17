
import streamlit as st
import pandas as pd
import joblib

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="E-Commerce Behaviour Intelligence",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOM STYLING
# =========================================================

st.markdown("""
<style>
.stApp {
    background: #0B1120;
    color: #E2E8F0;
}

[data-testid="stSidebar"] {
    background: #101B2D;
    border-right: 1px solid #243750;
}

.block-container {
    max-width: 1400px;
    padding: 2rem 2.5rem 3rem;
}

h1, h2, h3 {
    color: #F8FAFC;
}

p, label {
    color: #CBD5E1;
}

.hero {
    background: linear-gradient(120deg, #142B4A, #123C50);
    border: 1px solid #28516B;
    border-radius: 18px;
    padding: 30px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 34px;
    color: #FFFFFF;
    margin-bottom: 8px;
}

.hero p {
    color: #B9D4E5;
    font-size: 16px;
}

.eyebrow {
    color: #60A5FA;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.metric-card {
    background: linear-gradient(145deg, #142238, #111D30);
    border: 1px solid #29415E;
    border-radius: 15px;
    padding: 21px;
    min-height: 125px;
}

.metric-label {
    color: #94A3B8;
    font-size: 13px;
}

.metric-value {
    color: #F8FAFC;
    font-size: 27px;
    font-weight: 700;
    margin-top: 9px;
}

.metric-caption {
    color: #60A5FA;
    font-size: 12px;
    margin-top: 5px;
}

.panel {
    background: #111D30;
    border: 1px solid #263B55;
    border-radius: 16px;
    padding: 23px;
    margin-bottom: 18px;
}

.panel-title {
    color: #60A5FA;
    font-size: 17px;
    font-weight: 650;
}

.result-purchase {
    background: linear-gradient(120deg, #103B35, #123047);
    border: 1px solid #287C69;
    border-radius: 17px;
    padding: 25px;
}

.result-negative {
    background: linear-gradient(120deg, #263449, #17263A);
    border: 1px solid #49617C;
    border-radius: 17px;
    padding: 25px;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #2563EB, #0891B2);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 650;
    min-height: 44px;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    border: 1px solid #60A5FA;
    color: white;
}

[data-testid="stMetric"] {
    background: #142238;
    border: 1px solid #29415E;
    padding: 15px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #F8FAFC;
}

[data-testid="stProgressBar"] > div > div {
    background: #22C5C7;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background: #17263A;
}

.small-note {
    color: #8294AB;
    font-size: 12px;
    text-align: center;
}

hr {
    border-color: #263B55;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# LOAD MODEL
# =========================================================

@st.cache_resource
def load_model():
    return joblib.load("models/random_forest_model.pkl")

try:
    model = load_model()
except Exception as error:
    st.error("Unable to load the trained model.")
    st.exception(error)
    st.stop()

# =========================================================
# NAVIGATION
# =========================================================

def go_to_prediction():
    st.session_state["navigation"] = "Purchase Prediction"

if "navigation" not in st.session_state:
    st.session_state["navigation"] = "Overview"

with st.sidebar:
    st.markdown("## 🛒 E-COMMERCE BI")
    st.caption("BEHAVIOUR INTELLIGENCE PLATFORM")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Overview", "Purchase Prediction", "Model Insights"],
        key="navigation"
    )

    st.divider()

    st.markdown("#### PROJECT")
    st.caption("Online Shoppers Purchasing Intention")
    st.caption("12,330 browsing sessions")
    st.caption("Random Forest Classification")

    st.divider()
    st.markdown("#### TECHNOLOGY")
    st.caption("Python · Scikit-learn")
    st.caption("Streamlit · Pandas")

    st.divider()
    st.caption("Advanced Data Science Project")

# =========================================================
# REUSABLE METRIC CARD
# =========================================================

def metric_card(label, value, caption):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)

# =========================================================
# OVERVIEW DASHBOARD
# =========================================================

if page == "Overview":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">DATA SCIENCE · PREDICTIVE ANALYTICS</div>
        <h1>🛒 E-Commerce Behaviour Intelligence</h1>
        <p>
        Explore visitor behaviour, discover browsing patterns,
        and predict online purchase intention using machine learning.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Platform Overview")

    st.write(
        "An analytical platform that transforms e-commerce "
        "browsing-session data into behavioural insights and "
        "purchase predictions."
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("TOTAL SESSIONS", "12,330", "Dataset observations")

    with c2:
        metric_card("INPUT FEATURES", "20", "Predictive features")

    with c3:
        metric_card("SELECTED MODEL", "Random Forest", "Final classifier")

    with c4:
        metric_card("TEST ACCURACY", "71.78%", "Held-out test set")

    st.markdown("## Behavioural Insights")

    left, right = st.columns(2)

    with left:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">🧩 Behavioural Segmentation</div>
            <p>Two session groups identified through K-Means clustering.</p>
        </div>
        """, unsafe_allow_html=True)

        cluster_data = pd.DataFrame(
            {"Sessions": [10810, 1520]},
            index=["Cluster 0 · Lower engagement",
                   "Cluster 1 · Higher engagement"]
        )

        st.bar_chart(cluster_data, horizontal=True)

    with right:
        st.markdown("""
        <div class="panel">
            <div class="panel-title">🛍️ Purchase Rate by Cluster</div>
            <p>Observed purchase rates after clustering.</p>
        </div>
        """, unsafe_allow_html=True)

        purchase_data = pd.DataFrame(
            {"Purchase Rate (%)": [13.57, 29.01]},
            index=["Cluster 0", "Cluster 1"]
        )

        st.bar_chart(purchase_data)

    st.markdown("## Predictive Model Performance")

    performance = pd.DataFrame({
        "Model": [
            "Logistic Regression",
            "Decision Tree",
            "Random Forest"
        ],
        "CV F1-Score": [0.3964, 0.3798, 0.4250]
    }).set_index("Model")

    st.bar_chart(performance)

    st.info(
        "Higher-engagement sessions showed a 29.01% purchase rate, "
        "compared with 13.57% for lower-engagement sessions. "
        "This is an observed association, not proof of causation."
    )

    st.button(
        "Open Purchase Prediction →",
        on_click=go_to_prediction,
        use_container_width=True
    )

# =========================================================
# PURCHASE PREDICTION
# =========================================================

elif page == "Purchase Prediction":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">MACHINE LEARNING · INFERENCE</div>
        <h1>🔮 Purchase Intention Prediction</h1>
        <p>
        Enter browsing-session details to estimate the likelihood
        of an e-commerce purchase.
        </p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("prediction_form"):

        st.markdown("### 01 · Administrative Browsing")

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
        st.markdown("### 02 · Informational Browsing")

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
        st.markdown("### 03 · Product Browsing")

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
        st.markdown("### 04 · Browsing Behaviour")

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
        st.markdown("### 05 · Visitor Information")

        c1, c2 = st.columns(2)

        with c1:
            month = st.selectbox(
                "Month",
                ["Feb", "Mar", "May", "June", "Jul",
                 "Aug", "Sep", "Oct", "Nov", "Dec"]
            )

            visitor_type = st.selectbox(
                "Visitor Type",
                ["Returning_Visitor", "New_Visitor", "Other"]
            )

            weekend = st.selectbox(
                "Weekend",
                [False, True],
                format_func=lambda x: "Yes" if x else "No"
            )

        with c2:
            operating_systems = st.selectbox(
                "Operating System", list(range(1, 9))
            )

            browser = st.selectbox(
                "Browser", list(range(1, 14))
            )

            region = st.selectbox(
                "Region", list(range(1, 10))
            )

            traffic_type = st.selectbox(
                "Traffic Type", list(range(1, 21))
            )

        submitted = st.form_submit_button(
            "🚀 Generate Purchase Prediction",
            use_container_width=True
        )

    # =====================================================
    # PREDICTION LOGIC
    # =====================================================

    if submitted:

        total_pages = (
            administrative + informational + product_related
        )

        total_duration = (
            administrative_duration +
            informational_duration +
            product_related_duration
        )

        average_time = (
            total_duration / total_pages
            if total_pages > 0 else None
        )

        no_pages_visited = int(total_pages == 0)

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
            "NoPagesVisited": no_pages_visited,
            "Month": month,
            "OperatingSystems": operating_systems,
            "Browser": browser,
            "Region": region,
            "TrafficType": traffic_type,
            "VisitorType": visitor_type,
            "Weekend": weekend
        }])

        prediction = model.predict(input_data)[0]
        probabilities = model.predict_proba(input_data)[0]
        purchase_probability = float(probabilities[1])

        st.divider()
        st.markdown("## Prediction Results")

        c1, c2 = st.columns([1.5, 1])

        with c1:

            if prediction == 1:
                st.markdown("""
                <div class="result-purchase">
                    <div class="eyebrow">MODEL RESULT</div>
                    <h2>🛍️ Purchase Predicted</h2>
                    <p>The model classified this session
                    as a potential purchase session.</p>
                </div>
                """, unsafe_allow_html=True)

            else:
                st.markdown("""
                <div class="result-negative">
                    <div class="eyebrow">MODEL RESULT</div>
                    <h2>📌 No Purchase Predicted</h2>
                    <p>The model classified this session
                    as a non-purchase session.</p>
                </div>
                """, unsafe_allow_html=True)

        with c2:
            st.metric(
                "Estimated Purchase Probability",
                f"{purchase_probability * 100:.2f}%"
            )

            st.progress(purchase_probability)

            st.caption(
                "Probability estimated by the Random Forest model."
            )

        with st.expander("View calculated session features"):
            st.dataframe(input_data, use_container_width=True)

        st.caption(
            "Predictions are estimates and do not guarantee "
            "actual purchasing behaviour."
        )

# =========================================================
# MODEL INSIGHTS
# =========================================================

elif page == "Model Insights":

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">MODEL EVALUATION · ANALYTICS</div>
        <h1>🤖 Model Insights</h1>
        <p>
        Explore the predictive performance and evaluation
        results of the machine learning models.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Selected Model: Random Forest")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Test Accuracy", "71.78%")

    with c2:
        st.metric("CV F1-Score", "0.4250")

    with c3:
        st.metric("CV ROC-AUC", "0.7825")

    st.markdown("## Cross-Validation Comparison")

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

    st.markdown("## Model Development Details")

    st.markdown("""
    - Dataset: Online Shoppers Purchasing Intention Dataset
    - Total sessions: 12,330
    - Predictive features: 20
    - Models evaluated: Logistic Regression, Decision Tree and Random Forest
    - Evaluation: Stratified 5-Fold Cross-Validation
    - Clustering: K-Means with two clusters
    - Deployment: Streamlit Community Cloud
    """)

    st.info(
        "Random Forest achieved the strongest overall cross-validation "
        "F1-score and ROC-AUC among the evaluated models. "
        "Logistic Regression achieved higher recall."
    )

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown("""
<p class="small-note">
E-COMMERCE BEHAVIOUR INTELLIGENCE & PURCHASE PREDICTION
<br>
Advanced Data Science Project
</p>
""", unsafe_allow_html=True)
