
import streamlit as st
import joblib
import os
import pandas as pd
import numpy as np
import shap
import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="ConnectTel - Churn Prediction",
    page_icon="📊",
    layout="wide"
)


# -----------------------------
# CUSTOM DASHBOARD STYLING
# -----------------------------

st.markdown("""
<style>

.main {
    background-color: #F5F8FC;
}

[data-testid="stSidebar"] {
    background-color: #102A43;
}

[data-testid="stSidebar"] * {
    color: white;
}

h1 {
    color: #123B5D;
    font-weight: 800;
}

h2, h3 {
    color: #1D4E89;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #DCE6F1;
}

.stButton button {
    background-color: #1769AA;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)



# -----------------------------


# -----------------------------
# SIDEBAR
# -----------------------------

with st.sidebar:
    st.title("📊 ConnectTel")
    st.write("Customer Analytics Platform")

    st.divider()

    st.subheader("Project Modules")
    st.write("🏠 Churn Prediction")
    st.write("🤖 Machine Learning")
    st.write("📈 Risk Analysis")

    st.divider()

    st.caption(
        "Developed using Python, "
        "Scikit-learn and Streamlit"
    )

# LOAD TRAINED MODEL
# -----------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(
    BASE_DIR,
    "customer_churn_model.pkl"
)

model = joblib.load(model_path)




# -----------------------------
# SHAP EXPLAINABILITY
# -----------------------------

preprocessor = model.named_steps["preprocessor"]
lr_model = model.named_steps["model"]

# Load saved training reference data
background_path = os.path.join(
    BASE_DIR,
    "shap_background.pkl"
)

background_df = joblib.load(background_path)

# Transform reference data
background_data = preprocessor.transform(background_df)

# Get feature names
feature_names = preprocessor.get_feature_names_out()

# Create SHAP explainer
explainer = shap.LinearExplainer(
    lr_model,
    background_data
)

# -----------------------------
# DYNAMIC FIELD FUNCTIONS
# -----------------------------

def update_phone_service():

    if st.session_state.phone_service == "No":
        st.session_state.multiple_lines = "No phone service"

    elif st.session_state.multiple_lines == "No phone service":
        st.session_state.multiple_lines = "No"


def update_internet_service():

    fields = [
        "online_security",
        "online_backup",
        "device_protection",
        "tech_support",
        "streaming_tv",
        "streaming_movies"
    ]

    if st.session_state.internet_service == "No":

        for field in fields:
            st.session_state[field] = "No internet service"

    else:

        for field in fields:
            if st.session_state[field] == "No internet service":
                st.session_state[field] = "No"


# -----------------------------
# APPLICATION HEADER
# -----------------------------

st.title("📊 ConnectTel")
st.subheader("Customer Churn Prediction System")

st.write(
    "An intelligent Machine Learning application "
    "to predict customer churn."
)

st.divider()

# -----------------------------
# CUSTOMER INFORMATION
# -----------------------------

st.header("👤 Customer Information")

col1, col2 = st.columns(2)

with col1:

    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

    senior_citizen = st.selectbox(
        "Senior Citizen",
        [0, 1]
    )

    partner = st.selectbox(
        "Partner",
        ["Yes", "No"]
    )

    dependents = st.selectbox(
        "Dependents",
        ["Yes", "No"]
    )

    tenure = st.number_input(
        "Tenure (months)",
        min_value=0,
        max_value=72,
        value=12
    )

with col2:

    phone_service = st.selectbox(
        "Phone Service",
        ["Yes", "No"],
        key="phone_service",
        on_change=update_phone_service
    )

    multiple_lines = st.selectbox(
        "Multiple Lines",
        ["Yes", "No", "No phone service"],
        index=1,
        key="multiple_lines",
        disabled=(phone_service == "No")
    )


# -----------------------------
# INTERNET SERVICES
# -----------------------------

st.divider()
st.header("🌐 Internet Services")

internet_service = st.selectbox(
    "Internet Service",
    ["DSL", "Fiber optic", "No"],
    key="internet_service",
    on_change=update_internet_service
)

internet_disabled = internet_service == "No"

col3, col4 = st.columns(2)

with col3:

    online_security = st.selectbox(
        "Online Security",
        ["Yes", "No", "No internet service"],
        index=1,
        key="online_security",
        disabled=internet_disabled
    )

    online_backup = st.selectbox(
        "Online Backup",
        ["Yes", "No", "No internet service"],
        index=1,
        key="online_backup",
        disabled=internet_disabled
    )

    device_protection = st.selectbox(
        "Device Protection",
        ["Yes", "No", "No internet service"],
        index=1,
        key="device_protection",
        disabled=internet_disabled
    )

with col4:

    tech_support = st.selectbox(
        "Tech Support",
        ["Yes", "No", "No internet service"],
        index=1,
        key="tech_support",
        disabled=internet_disabled
    )

    streaming_tv = st.selectbox(
        "Streaming TV",
        ["Yes", "No", "No internet service"],
        index=1,
        key="streaming_tv",
        disabled=internet_disabled
    )

    streaming_movies = st.selectbox(
        "Streaming Movies",
        ["Yes", "No", "No internet service"],
        index=1,
        key="streaming_movies",
        disabled=internet_disabled
    )


# -----------------------------
# ACCOUNT INFORMATION
# -----------------------------

st.divider()
st.header("💳 Account Information")

col5, col6 = st.columns(2)

with col5:

    contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )

    paperless_billing = st.selectbox(
        "Paperless Billing",
        ["Yes", "No"]
    )

with col6:

    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )


# -----------------------------
# CHARGES INFORMATION
# -----------------------------

st.divider()
st.header("💰 Charges Information")

col7, col8 = st.columns(2)

with col7:

    monthly_charges = st.number_input(
        "Monthly Charges",
        min_value=0.0,
        value=70.0
    )

with col8:

    total_charges = st.number_input(
        "Total Charges",
        min_value=0.0,
        value=840.0
    )


# -----------------------------
# PREDICTION
# -----------------------------

st.divider()

if st.button(
    "Predict Customer Churn",
    type="primary",
    use_container_width=True
):

    input_data = pd.DataFrame([{

        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges

    }])

    # Predict probability
    probability = model.predict_proba(input_data)[0][1]

    # Classification threshold
    prediction = "Yes" if probability >= 0.55 else "No"

    # Display results
    st.divider()
    st.header("📈 Customer Churn Analysis")

    result_col1, result_col2 = st.columns(2)

    with result_col1:

        st.metric(
            "Churn Probability",
            f"{probability * 100:.2f}%"
        )

    with result_col2:

        if probability >= 0.55:
            st.error("HIGH RISK")

        elif probability >= 0.30:
            st.warning("MEDIUM RISK")

        else:
            st.success("LOW RISK")

    st.progress(float(probability))

    # Prediction result
    st.subheader("Prediction Result")

    if prediction == "Yes":

        st.error(
            "Customer is Likely to Churn!"
        )

    else:

        st.success(
            "Customer is Not Likely to Churn."
        )

    # Business recommendations
    st.divider()
    st.subheader("💡 Business Recommendations")

    if probability >= 0.55:

        st.write(
            "- Contact the customer with a personalized retention offer."
        )

        st.write(
            "- Review customer satisfaction and service concerns."
        )

        st.write(
            "- Explore suitable contract and pricing options."
        )

    elif probability >= 0.30:

        st.write(
            "- Monitor customer satisfaction regularly."
        )

        st.write(
            "- Consider suitable service improvements."
        )

        st.write(
            "- Maintain regular customer engagement."
        )

    else:

        st.write(
            "- Continue providing reliable customer service."
        )

        st.write(
            "- Maintain customer engagement."
        )

        st.write(
            "- Monitor customer needs over time."
        )

    st.caption(
        "Predictions are estimates from the trained machine learning model. "
        "Risk categories are project-defined."
    )


    # -----------------------------
    # SHAP CUSTOMER EXPLANATION
    # -----------------------------

    st.divider()
    st.subheader("🔍 Why This Customer Received This Prediction")

    # Transform the current customer's input
    customer_transformed = preprocessor.transform(input_data)

    # Calculate SHAP values
    customer_shap = explainer(customer_transformed)

    shap_values_array = np.asarray(customer_shap.values).reshape(-1)

    # Create feature importance dataframe
    shap_df = pd.DataFrame({
        "Feature": feature_names,
        "SHAP Value": shap_values_array
    })

    # Select top five influential features
    shap_df["Importance"] = shap_df["SHAP Value"].abs()

    shap_df = shap_df.nlargest(5, "Importance")
    shap_df = shap_df.sort_values("SHAP Value")

    # Create chart
    fig, ax = plt.subplots(figsize=(10, 5))

    colors = [
        "#E74C3C" if value > 0 else "#2874A6"
        for value in shap_df["SHAP Value"]
    ]

    ax.barh(
        shap_df["Feature"],
        shap_df["SHAP Value"],
        color=colors
    )

    ax.axvline(0, color="black", linewidth=0.8)

    ax.set_title("Top 5 Factors Influencing Churn Prediction")
    ax.set_xlabel("SHAP Value (Log-Odds Contribution)")
    ax.set_ylabel("Customer Features")

    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.caption(
        "Red indicates a contribution towards churn; "
        "blue indicates a contribution away from churn. "
        "SHAP values explain model output, not causation."
    )


