# import streamlit as st
# import pandas as pd
# import numpy as np
# import joblib

# # Load the trained model
# model = joblib.load(r"C:\Users\ybali\MACHINE LEARNING PROJECTS\Customer Churn ML Project\final_gb_classifier.pkl")

# # Function to preprocess input data
# def preprocess_input(data):
#     # Convert input data to DataFrame
#     df = pd.DataFrame(data, index=[0])
    
#     # Convert categorical variables to numeric
#     df['InternetService'] = df['InternetService'].map({'DSL': 0, 'Fiber optic': 1, 'No': 2})
#     df['Contract'] = df['Contract'].map({'Month-to-month': 0, 'One year': 1, 'Two year': 2})
#     df['PaymentMethod'] = df['PaymentMethod'].map({'Electronic check': 0, 'Mailed check': 1, 'Bank transfer (automatic)': 2, 'Credit card (automatic)': 3})
    
#     # Return preprocessed DataFrame
#     return df

# # Streamlit UI
# st.title("Customer Churn Prediction")

# # Collect user inputs
# gender = st.radio("Gender", [0, 1])
# senior_citizen = st.radio("Senior Citizen", [0, 1])
# partner = st.radio("Partner", [0, 1])
# dependents = st.radio("Dependents", [0, 1])
# phone_service = st.radio("Phone Service", [0, 1])
# multiple_lines = st.radio("Multiple Lines", [0, 1])
# internet_service = st.selectbox("Internet Service", ['DSL', 'Fiber optic', 'No'])
# online_security = st.radio("Online Security", [0, 1, 2])
# online_backup = st.radio("Online Backup", [0, 1, 2])
# device_protection = st.radio("Device Protection", [0, 1, 2])
# tech_support = st.radio("Tech Support", [0, 1, 2])
# streaming_tv = st.radio("Streaming TV", [0, 1])
# streaming_movies = st.radio("Streaming Movies", [0, 1])
# contract = st.selectbox("Contract", ['Month-to-month', 'One year', 'Two year'])
# paperless_billing = st.radio("Paperless Billing", [0, 1])
# payment_method = st.selectbox("Payment Method", ['Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)'])
# monthly_charges = st.number_input("Monthly Charges", value=0.0)
# total_charges = st.number_input("Total Charges", value=0.0)
# tenure_group = st.number_input("Tenure Group", value=0)

# # Make prediction
# if st.button("Predict"):
#     # Create dictionary from user inputs
#     user_data = {
#         'gender': gender,
#         'SeniorCitizen': senior_citizen,
#         'Partner': partner,
#         'Dependents': dependents,
#         'PhoneService': phone_service,
#         'MultipleLines': multiple_lines,
#         'InternetService': internet_service,
#         'OnlineSecurity': online_security,
#         'OnlineBackup': online_backup,
#         'DeviceProtection': device_protection,
#         'TechSupport': tech_support,
#         'StreamingTV': streaming_tv,
#         'StreamingMovies': streaming_movies,
#         'Contract': contract,
#         'PaperlessBilling': paperless_billing,
#         'PaymentMethod': payment_method,
#         'MonthlyCharges': monthly_charges,
#         'TotalCharges': total_charges,
#         'tenure_group': tenure_group
#     }
    
#     # Preprocess input data
#     processed_data = preprocess_input(user_data)
    
#     # Make prediction
#     prediction = model.predict(processed_data)
    
#     # Display prediction result
#     if prediction[0] == 1:
#         st.write("The customer is likely to churn.")
#     else:
#         st.write("The customer is likely to stay.")





# import streamlit as st
# import pandas as pd
# import joblib
# from pathlib import Path

# # -------------------------------
# # PAGE CONFIGURATION
# # -------------------------------

# st.set_page_config(
#     page_title="Customer Churn Prediction",
#     page_icon="📊",
#     layout="wide"
# )

# # -------------------------------
# # LOAD TRAINED MODEL
# # -------------------------------

# model_path = Path(__file__).parent / "final_gb_classifier.pkl"

# @st.cache_resource
# def load_model(path):
#     return joblib.load(path)    

# model = load_model(model_path)

# # -------------------------------
# # APPLICATION HEADER
# # -------------------------------

# st.title("📊 Customer Churn Prediction")
# st.markdown(
#     "Predict whether a customer is likely to leave the service "
#     "using Machine Learning."
# )

# st.divider()

# # -------------------------------
# # INPUT SECTION
# # -------------------------------

# st.subheader("👤 Customer Information")

# col1, col2, col3 = st.columns(3)

# with col1:
#     gender = st.selectbox("Gender", ["Male", "Female"])
#     senior_citizen = st.selectbox("Senior Citizen", [0, 1])
#     partner = st.selectbox("Partner", [0, 1])
#     dependents = st.selectbox("Dependents", [0, 1])
#     tenure_group = st.number_input(
#         "Tenure Group",
#         min_value=0,
#         max_value=10,
#         value=1
#     )

# with col2:
#     phone_service = st.selectbox("Phone Service", [0, 1])
#     multiple_lines = st.selectbox("Multiple Lines", [0, 1])
#     internet_service = st.selectbox(
#         "Internet Service",
#         ["DSL", "Fiber optic", "No"]
#     )
#     online_security = st.selectbox("Online Security", [0, 1, 2])
#     online_backup = st.selectbox("Online Backup", [0, 1, 2])
#     device_protection = st.selectbox("Device Protection", [0, 1, 2])

# with col3:
#     tech_support = st.selectbox("Tech Support", [0, 1, 2])
#     streaming_tv = st.selectbox("Streaming TV", [0, 1])
#     streaming_movies = st.selectbox("Streaming Movies", [0, 1])
#     contract = st.selectbox(
#         "Contract",
#         ["Month-to-month", "One year", "Two year"]
#     )
#     paperless_billing = st.selectbox("Paperless Billing", [0, 1])
#     payment_method = st.selectbox(
#         "Payment Method",
#         [
#             "Electronic check",
#             "Mailed check",
#             "Bank transfer (automatic)",
#             "Credit card (automatic)"
#         ]
#     )

# st.divider()

# st.subheader("💰 Billing Information")

# col1, col2 = st.columns(2)

# with col1:
#     monthly_charges = st.number_input(
#         "Monthly Charges ($)",
#         min_value=0.0,
#         value=50.0
#     )

# with col2:
#     total_charges = st.number_input(
#         "Total Charges ($)",
#         min_value=0.0,
#         value=500.0
#     )

# # -------------------------------
# # PREPROCESSING FUNCTION
# # -------------------------------

# def preprocess_input(data):

#     df = pd.DataFrame([data])

#     categorical_mappings = {
#         "gender": {"Female": 0, "Male": 1},
#         "InternetService": {
#             "DSL": 0,
#             "Fiber optic": 1,
#             "No": 2
#         },
#         "Contract": {
#             "Month-to-month": 0,
#             "One year": 1,
#             "Two year": 2
#         },
#         "PaymentMethod": {
#             "Electronic check": 0,
#             "Mailed check": 1,
#             "Bank transfer (automatic)": 2,
#             "Credit card (automatic)": 3
#         }
#     }

#     for column, mapping in categorical_mappings.items():
#         df[column] = df[column].map(mapping)

#     return df


# # -------------------------------
# # PREDICTION
# # -------------------------------

# if st.button("🔍 Predict Customer Churn", use_container_width=True):

#     user_data = {
#         "gender": gender,
#         "SeniorCitizen": senior_citizen,
#         "Partner": partner,
#         "Dependents": dependents,
#         "PhoneService": phone_service,
#         "MultipleLines": multiple_lines,
#         "InternetService": internet_service,
#         "OnlineSecurity": online_security,
#         "OnlineBackup": online_backup,
#         "DeviceProtection": device_protection,
#         "TechSupport": tech_support,
#         "StreamingTV": streaming_tv,
#         "StreamingMovies": streaming_movies,
#         "Contract": contract,
#         "PaperlessBilling": paperless_billing,
#         "PaymentMethod": payment_method,
#         "MonthlyCharges": monthly_charges,
#         "TotalCharges": total_charges,
#         "tenure_group": tenure_group
#     }

#     try:

#         processed_data = preprocess_input(user_data)

#         prediction = model.predict(processed_data)

#         st.divider()
#         st.subheader("📈 Prediction Results")

#         if prediction[0] == 1:

#             st.error("⚠️ Customer is likely to churn.")

#         else:

#             st.success("✅ Customer is likely to stay.")

#         # Display churn probability if supported
#         if hasattr(model, "predict_proba"):

#             probabilities = model.predict_proba(processed_data)[0]

#             churn_probability = probabilities[1] * 100

#             st.metric(
#                 "Churn Probability",
#                 f"{churn_probability:.2f}%"
#             )

#             st.progress(float(probabilities[1]))

#     except Exception as e:

#         st.error(f"Prediction failed: {e}")
        
        
        
        
        
        
#         import matplotlib.pyplot as plt

# # Store prediction history
# if "history" not in st.session_state:
#     st.session_state.history = []
    
    
    
#     # Save prediction
# st.session_state.history.append({
#     "Prediction": (
#         "Churn" if prediction[0] == 1 else "Stay"
#     )
# })



# st.divider()

# st.header("📊 Prediction Analytics Dashboard")

# history = pd.DataFrame(st.session_state.history)

# if not history.empty:

#     total = len(history)
#     churn = (history["Prediction"] == "Churn").sum()
#     stay = (history["Prediction"] == "Stay").sum()

#     col1, col2, col3 = st.columns(3)

#     col1.metric("Total Predictions", total)
#     col2.metric("Churn Predictions", churn)
#     col3.metric("Stay Predictions", stay)

#     st.subheader("Customer Prediction Distribution")

#     chart_data = pd.DataFrame({
#         "Customer Status": ["Churn", "Stay"],
#         "Count": [churn, stay]
#     })

#     st.bar_chart(
#         chart_data.set_index("Customer Status")
#     )

#     st.subheader("Prediction History")
#     st.dataframe(history, use_container_width=True)

# else:
#     st.info("No prediction history available yet.")






import streamlit as st
import pandas as pd
import joblib

from pathlib import Path
from datetime import datetime


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# 2. LOAD MACHINE LEARNING MODEL
# ==========================================

MODEL_PATH = Path(__file__).parent / "final_gb_classifier.pkl"


@st.cache_resource
def load_model(path):

    return joblib.load(path)


if not MODEL_PATH.exists():

    st.error("Model file not found!")

    st.stop()


try:

    model = load_model(MODEL_PATH)

except Exception as e:

    st.error(f"Unable to load model: {e}")

    st.stop()


# ==========================================
# 3. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main-title {
    font-size: 36px;
    font-weight: bold;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: gray;
    font-size: 16px;
}

div[data-testid="stMetric"] {
    background-color: #f0f2f6;
    padding: 15px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. APPLICATION HEADER
# ==========================================

st.markdown(
    '<div class="main-title">📊 Customer Churn Prediction</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Machine Learning Powered Customer Retention System'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# 5. SESSION STATE
# ==========================================

if "history" not in st.session_state:

    st.session_state.history = []


# ==========================================
# 6. CUSTOMER INFORMATION
# ==========================================

st.header("👤 Customer Information")

col1, col2, col3 = st.columns(3)


with col1:

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    senior_citizen = st.selectbox(
        "Senior Citizen",
        [0, 1]
    )

    partner = st.selectbox(
        "Partner",
        [0, 1]
    )

    dependents = st.selectbox(
        "Dependents",
        [0, 1]
    )

    tenure_group = st.number_input(
        "Tenure Group",
        min_value=0,
        max_value=10,
        value=1
    )


with col2:

    phone_service = st.selectbox(
        "Phone Service",
        [0, 1]
    )

    multiple_lines = st.selectbox(
        "Multiple Lines",
        [0, 1]
    )

    internet_service = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

    online_security = st.selectbox(
        "Online Security",
        [0, 1, 2]
    )

    online_backup = st.selectbox(
        "Online Backup",
        [0, 1, 2]
    )

    device_protection = st.selectbox(
        "Device Protection",
        [0, 1, 2]
    )


with col3:

    tech_support = st.selectbox(
        "Tech Support",
        [0, 1, 2]
    )

    streaming_tv = st.selectbox(
        "Streaming TV",
        [0, 1]
    )

    streaming_movies = st.selectbox(
        "Streaming Movies",
        [0, 1]
    )

    contract = st.selectbox(
        "Contract",
        [
            "Month-to-month",
            "One year",
            "Two year"
        ]
    )

    paperless_billing = st.selectbox(
        "Paperless Billing",
        [0, 1]
    )

    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )


# ==========================================
# 7. BILLING INFORMATION
# ==========================================

st.divider()

st.header("💰 Billing Information")

col1, col2 = st.columns(2)


with col1:

    monthly_charges = st.number_input(
        "Monthly Charges ($)",
        min_value=0.0,
        value=50.0
    )


with col2:

    total_charges = st.number_input(
        "Total Charges ($)",
        min_value=0.0,
        value=500.0
    )


# ==========================================
# 8. PREPROCESSING FUNCTION
# ==========================================

def preprocess_input(data):

    df = pd.DataFrame([data])

    mappings = {

        "gender": {
            "Female": 0,
            "Male": 1
        },

        "InternetService": {
            "DSL": 0,
            "Fiber optic": 1,
            "No": 2
        },

        "Contract": {
            "Month-to-month": 0,
            "One year": 1,
            "Two year": 2
        },

        "PaymentMethod": {
            "Electronic check": 0,
            "Mailed check": 1,
            "Bank transfer (automatic)": 2,
            "Credit card (automatic)": 3
        }

    }

    for column, mapping in mappings.items():

        df[column] = df[column].map(mapping)

    if df.isnull().any().any():

        raise ValueError(
            "Missing values detected during preprocessing."
        )

    # Match training feature order when available.
    if hasattr(model, "feature_names_in_"):

        expected_columns = list(model.feature_names_in_)

        missing_columns = [
            col for col in expected_columns
            if col not in df.columns
        ]

        if missing_columns:

            raise ValueError(
                f"Missing model features: {missing_columns}"
            )

        df = df[expected_columns]

    return df


# ==========================================
# 9. PREDICTION FUNCTION
# ==========================================

def predict_churn(processed_data):

    prediction = model.predict(processed_data)[0]

    churn_probability = None

    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba(
            processed_data
        )[0]

        classes = list(model.classes_)

        churn_index = classes.index(1)

        churn_probability = probabilities[churn_index] * 100

    return prediction, churn_probability


# ==========================================
# 10. PREDICTION BUTTON
# ==========================================

st.divider()

if st.button(
    "🔍 Predict Customer Churn",
    use_container_width=True
):

    user_data = {

        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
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
        "TotalCharges": total_charges,
        "tenure_group": tenure_group

    }

    try:

        processed_data = preprocess_input(user_data)

        prediction, probability = predict_churn(
            processed_data
        )

        st.divider()

        st.header("📈 Prediction Results")

        if prediction == 1:

            st.error(
                "⚠️ Customer is likely to churn!"
            )

        else:

            st.success(
                "✅ Customer is likely to stay!"
            )

        if probability is not None:

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Churn Probability",
                    f"{probability:.2f}%"
                )

            with col2:

                st.metric(
                    "Retention Probability",
                    f"{100 - probability:.2f}%"
                )

            st.progress(
                min(max(probability / 100, 0.0), 1.0)
            )

            # Risk classification

            if probability >= 70:

                st.error("Risk Level: HIGH")

            elif probability >= 40:

                st.warning("Risk Level: MEDIUM")

            else:

                st.success("Risk Level: LOW")

        # ==================================
        # SAVE PREDICTION HISTORY
        # ==================================

        st.session_state.history.append({

            "Date": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),

            "Prediction": (
                "Churn" if prediction == 1 else "Stay"
            ),

            "Churn Probability": (
                round(probability, 2)
                if probability is not None
                else None
            ),

            "Monthly Charges": monthly_charges,

            "Contract": contract

        })

        st.toast("Prediction saved successfully!")

    except Exception as e:

        st.error(
            f"Prediction failed: {e}"
        )


# ==========================================
# 11. ANALYTICS DASHBOARD
# ==========================================

st.divider()

st.header("📊 Prediction Analytics Dashboard")

history = pd.DataFrame(
    st.session_state.history
)


if not history.empty:

    total = len(history)

    churn = (
        history["Prediction"] == "Churn"
    ).sum()

    stay = (
        history["Prediction"] == "Stay"
    ).sum()


    # METRICS

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Predictions",
        total
    )

    col2.metric(
        "Churn Predictions",
        churn
    )

    col3.metric(
        "Stay Predictions",
        stay
    )


    # CHART

    st.subheader(
        "Customer Prediction Distribution"
    )

    chart_data = pd.DataFrame({

        "Customer Status": [
            "Churn",
            "Stay"
        ],

        "Count": [
            churn,
            stay
        ]

    })

    st.bar_chart(
        chart_data.set_index(
            "Customer Status"
        )
    )


    # HISTORY TABLE

    st.subheader(
        "📋 Prediction History"
    )

    st.dataframe(
        history,
        use_container_width=True
    )


    # DOWNLOAD HISTORY

    csv = history.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(

        label="📥 Download Prediction History",

        data=csv,

        file_name="customer_churn_history.csv",

        mime="text/csv"

    )


    # CLEAR HISTORY

    if st.button("🗑️ Clear Prediction History"):

        st.session_state.history = []

        st.rerun()


else:

    st.info(
        "No prediction history available yet. "
        "Make your first prediction!"
    )


# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.caption(
    "Customer Churn Prediction | "
    "Machine Learning Project | "
    "Developed using Python and Streamlit"
)
