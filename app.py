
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
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>
    .stApp {
        background: #0B1120;
        color: #E5E7EB;
    }

    [data-testid="stSidebar"] {
        background: #111827;
        border-right: 1px solid #263449;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1250px;
    }

    .hero {
        background: linear-gradient(120deg, #142B4A, #123C50);
        padding: 30px;
        border-radius: 18px;
        border: 1px solid #28516B;
        margin-bottom: 25px;
    }

    .hero h1 {
        color: #F8FAFC;
        font-size: 34px;
        margin-bottom: 8px;
    }

    .hero p {
        color: #B9D4E5;
        font-size: 16px;
        margin-bottom: 0;
    }

    .section-card {
        background: #111D30;
        padding: 22px;
        border-radius: 15px;
        border: 1px solid #263B55;
        margin-bottom: 18px;
    }

    .section-card h3 {
        color: #60A5FA;
        margin-top: 0;
    }

    .metric-card {
        background: #142238;
        padding: 22px;
        border-radius: 15px;
        border: 1px solid #29415E;
        min-height: 125px;
    }

    .metric-label {
        color: #94A3B8;
        font-size: 14px;
    }

    .metric-value {
        color: #F8FAFC;
        font-size: 27px;
        font-weight: 700;
        margin-top: 8px;
    }

    .result-card {
        background: linear-gradient(120deg, #123B35, #123047);
        border: 1px solid #287C69;
        border-radius: 17px;
        padding: 25px;
        margin-top: 20px;
    }

    .result-card h2 {
        color: #6EE7B7;
        margin-bottom: 8px;
    }

    .result-card p {
        color: #C7E9DF;
    }

    div.stButton > button,
    div.stFormSubmitButton > button {
        background: linear-gradient(90deg, #2563EB, #0891B2);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 11px 20px;
        font-weight: 600;
        width: 100%;
    }

    div.stButton > button:hover,
    div.stFormSubmitButton > button:hover {
        border: 1px solid #60A5FA;
        color: white;
    }

    h1, h2, h3 {
        color: #F8FAFC;
    }

    .small-note {
        color: #94A3B8;
        font-size: 13px;
    }

    hr {
        border-color: #263449;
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
    st.error("The trained model could not be loaded.")
    st.exception(error)
    st.stop()

# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:
    st.markdown("## 🛒 E-Commerce BI")
    st.caption("Behaviour Intelligence Platform")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Overview", "Purchase Prediction", "About Model"],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("### Project Information")
    st.caption("Predictive Analytics")
    st.caption("Unsupervised Learning")
    st.caption("Random Forest Classifier")

    st.divider()
    st.caption("Developed as an Advanced Data Science project.")

# =========================================================
# OVERVIEW PAGE
# =========================================================

if page == "Overview":

    st.markdown("""
    <div class="hero">
        <h1>🛒 E-Commerce Behaviour Intelligence</h1>
        <p>
        Understand browsing patterns, discover behavioural segments,
        and predict online purchase intention using machine learning.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Platform Overview")
    st.write(
        "This platform uses browsing-session information to estimate "
        "whether an e-commerce visitor is likely to make a purchase."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Dataset Sessions</div>
            <div class="metric-value">12,330</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Predictive Models</div>
            <div class="metric-value">3</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Selected Model</div>
            <div class="metric-value">Random Forest</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## What can this platform do?")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="section-card">
            <h3>📊 Behaviour Analysis</h3>
            Examine browsing duration, page visits,
            bounce rates, exit rates and visitor characteristics.
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="section-card">
            <h3>🤖 Purchase Prediction</h3>
            Use a trained Random Forest model to
            estimate the likelihood of a purchase.
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-card">
        <h3>🎯 Project Objective</h3>
        Transform e-commerce browsing-session data into useful
        behavioural insights and predictive information that
        can support data-driven business decisions.
    </div>
    """, unsafe_allow_html=True)

    if st.button("Start Purchase Prediction →"):
        st.session_state["selected_page"] = "Purchase Prediction"
        st.rerun()

# =========================================================
# PURCHASE PREDICTION PAGE
# =========================================================

elif page == "Purchase Prediction":

    st.markdown("""
    <div class="hero">
        <h1>🔮 Purchase Intention Prediction</h1>
        <p>
        Enter browsing-session information to estimate
        the visitor's purchase behaviour.
        </p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("prediction_form"):

        st.markdown("### 01 · Administrative Browsing")

        col1, col2 = st.columns(2)

        with col1:
            administrative = st.number_input(
                "Administrative Pages",
                min_value=0,
                value=3
            )

        with col2:
            administrative_duration = st.number_input(
                "Administrative Duration (seconds)",
                min_value=0.0,
                value=100.0
            )

        st.divider()
        st.markdown("### 02 · Informational Browsing")

        col1, col2 = st.columns(2)

        with col1:
            informational = st.number_input(
                "Informational Pages",
                min_value=0,
                value=1
            )

        with col2:
            informational_duration = st.number_input(
                "Informational Duration (seconds)",
                min_value=0.0,
                value=50.0
            )

        st.divider()
        st.markdown("### 03 · Product Browsing")

        col1, col2 = st.columns(2)

        with col1:
            product_related = st.number_input(
                "Product-Related Pages",
                min_value=0,
                value=30
            )

        with col2:
            product_related_duration = st.number_input(
                "Product-Related Duration (seconds)",
                min_value=0.0,
                value=1200.0
            )

        st.divider()
        st.markdown("### 04 · Browsing Behaviour")

        col1, col2 = st.columns(2)

        with col1:
            bounce_rates = st.number_input(
                "Bounce Rate",
                min_value=0.0,
                max_value=1.0,
                value=0.01,
                step=0.01,
                format="%.3f"
            )

        with col2:
            exit_rates = st.number_input(
                "Exit Rate",
                min_value=0.0,
                max_value=1.0,
                value=0.02,
                step=0.01,
                format="%.3f"
            )

        special_day = st.slider(
            "Special Day",
            min_value=0.0,
            max_value=1.0,
            value=0.0,
            step=0.1
        )

        st.divider()
        st.markdown("### 05 · Visitor Information")

        col1, col2 = st.columns(2)

        with col1:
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

        with col2:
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
            "🚀 Predict Purchase Behaviour"
        )

    # =====================================================
    # FEATURE ENGINEERING AND PREDICTION
    # =====================================================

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

        no_pages_visited = int(total_pages == 0)

        input_data = pd.DataFrame([{
            'Administrative': administrative,
            'Administrative_Duration': administrative_duration,
            'Informational': informational,
            'Informational_Duration': informational_duration,
            'ProductRelated': product_related,
            'ProductRelated_Duration': product_related_duration,
            'BounceRates': bounce_rates,
            'ExitRates': exit_rates,
            'SpecialDay': special_day,
            'TotalPagesVisited': total_pages,
            'TotalBrowsingDuration': total_duration,
            'AverageTimePerPage': average_time,
            'NoPagesVisited': no_pages_visited,
            'Month': month,
            'OperatingSystems': operating_systems,
            'Browser': browser,
            'Region': region,
            'TrafficType': traffic_type,
            'VisitorType': visitor_type,
            'Weekend': weekend
        }])

        prediction = model.predict(input_data)[0]
        probabilities = model.predict_proba(input_data)[0]

        purchase_probability = float(probabilities[1])

        st.divider()
        st.markdown("## Prediction Results")

        col1, col2 = st.columns(2)

        with col1:
            if prediction == 1:
                st.markdown("""
                <div class="result-card">
                    <h2>🛍️ Purchase Predicted</h2>
                    <p>The model predicts that this session
                    belongs to the purchase class.</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="section-card">
                    <h3>📌 No Purchase Predicted</h3>
                    <p>The model predicts that this session
                    belongs to the non-purchase class.</p>
                </div>
                """, unsafe_allow_html=True)

        with col2:
            st.markdown("### Estimated Purchase Probability")
            st.metric(
                "Purchase Probability",
                f"{purchase_probability * 100:.2f}%"
            )

            st.progress(purchase_probability)

        st.caption(
            "This is a model-estimated probability, not a guarantee "
            "of an actual purchase."
        )

        with st.expander("View calculated session features"):
            st.dataframe(input_data, use_container_width=True)

# =========================================================
# ABOUT MODEL PAGE
# =========================================================

elif page == "About Model":

    st.markdown("""
    <div class="hero">
        <h1>🤖 About the Predictive Model</h1>
        <p>Understanding the machine learning system behind the platform.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Selected Model: Random Forest")

    st.write(
        "Random Forest is an ensemble learning algorithm that combines "
        "multiple decision trees to generate predictions."
    )

    st.markdown("### Model Evaluation Results")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Test Accuracy", "71.78%")

    with col2:
        st.metric("Cross-Validation F1", "0.4250")

    with col3:
        st.metric("Cross-Validation ROC-AUC", "0.7825")

    st.markdown("### Model Development")

    st.markdown("""
    - Dataset: Online Shoppers Purchasing Intention Dataset
    - Total sessions: 12,330
    - Predictive models: Logistic Regression, Decision Tree and Random Forest
    - Evaluation: Stratified 5-Fold Cross-Validation
    - Clustering: K-Means with two behavioural clusters
    - Deployment: Streamlit Community Cloud
    """)

    st.info(
        "The model estimates purchase behaviour using browsing-session "
        "features. Predictions are intended for analytical purposes "
        "and should not be treated as guaranteed outcomes."
    )

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown(
    '<p class="small-note" style="text-align:center;">'
    'E-Commerce Behaviour Intelligence & Purchase Prediction '
    '| Advanced Data Science Project'
    '</p>',
    unsafe_allow_html=True
)
