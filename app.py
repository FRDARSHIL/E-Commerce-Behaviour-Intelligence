import streamlit as st
import pandas as pd
import joblib

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="E-Commerce Purchase Predictor",
    page_icon="🛒",
    layout="wide"
)

# --------------------------------------------------
# LOAD TRAINED MODEL
# --------------------------------------------------

@st.cache_resource
def load_model():
    return joblib.load("models/random_forest_model.pkl")

model = load_model()

# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("🛒 E-Commerce Behaviour Intelligence")
st.subheader("Purchase Intention Prediction")

st.write(
    "Analyze browsing-session behaviour and predict "
    "whether a visitor is likely to make a purchase."
)

st.divider()

# --------------------------------------------------
# USER INPUT FORM
# --------------------------------------------------

st.header("Enter Browsing Session Details")

with st.form("prediction_form"):

    st.subheader("1. Administrative Browsing")

    col1, col2 = st.columns(2)

    with col1:
        administrative = st.number_input(
            "Administrative Pages Visited",
            min_value=0,
            value=0
        )

    with col2:
        administrative_duration = st.number_input(
            "Administrative Duration (seconds)",
            min_value=0.0,
            value=0.0
        )

    st.subheader("2. Informational Browsing")

    col1, col2 = st.columns(2)

    with col1:
        informational = st.number_input(
            "Informational Pages Visited",
            min_value=0,
            value=0
        )

    with col2:
        informational_duration = st.number_input(
            "Informational Duration (seconds)",
            min_value=0.0,
            value=0.0
        )

    st.subheader("3. Product Browsing")

    col1, col2 = st.columns(2)

    with col1:
        product_related = st.number_input(
            "Product-Related Pages Visited",
            min_value=0,
            value=10
        )

    with col2:
        product_related_duration = st.number_input(
            "Product-Related Duration (seconds)",
            min_value=0.0,
            value=300.0
        )

    st.subheader("4. Browsing Behaviour")

    col1, col2 = st.columns(2)

    with col1:
        bounce_rates = st.number_input(
            "Bounce Rate",
            min_value=0.0,
            max_value=1.0,
            value=0.02,
            step=0.01
        )

    with col2:
        exit_rates = st.number_input(
            "Exit Rate",
            min_value=0.0,
            max_value=1.0,
            value=0.04,
            step=0.01
        )

    special_day = st.slider(
        "Special Day",
        min_value=0.0,
        max_value=1.0,
        value=0.0,
        step=0.1
    )

    st.subheader("5. Visitor Information")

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
        "Predict Purchase Behaviour",
        use_container_width=True
    )

# --------------------------------------------------
# FEATURE ENGINEERING
# --------------------------------------------------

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

    # --------------------------------------------------
    # PREPARE INPUT DATA
    # --------------------------------------------------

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

    # --------------------------------------------------
    # MAKE PREDICTION
    # --------------------------------------------------

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]

    purchase_probability = probabilities[1] * 100

    st.divider()
    st.header("Prediction Results")

    col1, col2 = st.columns(2)

    with col1:
        if prediction == 1:
            st.success("🛍️ Purchase Predicted")
        else:
            st.info("No Purchase Predicted")

    with col2:
        st.metric(
            "Estimated Purchase Probability",
            f"{purchase_probability:.2f}%"
        )

    st.progress(float(probabilities[1]))

    st.caption(
        "The probability represents the model's estimated "
        "purchase probability, not a guarantee of an actual purchase."
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "E-Commerce Behaviour Intelligence & Purchase Prediction | "
    "Powered by Machine Learning"
)
