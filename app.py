import streamlit as st
import pandas as pd
import joblib

# ----------------------------------------
# Load trained model
# ----------------------------------------
model = joblib.load("rf_coe_model.pkl")

# ----------------------------------------
# Page Configuration
# ----------------------------------------
st.set_page_config(
    page_title="Singapore COE Premium Predictor",
    page_icon="🚗",
    layout="centered"
)

# ----------------------------------------
# Title
# ----------------------------------------
st.title("🚘 Singapore COE Premium Predictor")
st.subheader("Predict COE Premium Prices")

st.write(
    "This application uses Machine Learning to predict Singapore COE premium prices based on historical bidding information."
)

st.divider()

# ----------------------------------------
# Sidebar
# ----------------------------------------
st.sidebar.header("About")

st.sidebar.write("""

The prediction is generated using a Random Forest Regressor trained on historical Singapore COE bidding data.

The model considers:

- Vehicle Category
- Bidding Number
- Quota
- Successful Bids
- Bids Received
- Year
- Month
""")

# ----------------------------------------
# Input Section
# ----------------------------------------
st.header("COE Information")

vehicle_class = st.selectbox(
    "Vehicle Category",
    [
        "Category A",
        "Category B",
        "Category C",
        "Category D",
        "Category E"
    ]
)

bidding_no = st.selectbox(
    "Bidding Number",
    [1, 2]
)

quota = st.number_input(
    "Quota",
    min_value=1,
    value=500
)

bids_success = st.number_input(
    "Successful Bids",
    min_value=1,
    value=450
)

bids_received = st.number_input(
    "Bids Received",
    min_value=1,
    value=520
)

year = st.number_input(
    "Year",
    min_value=1990,
    max_value=2035,
    value=2026
)

month = st.selectbox(
    "Month",
    list(range(1, 13))
)

st.divider()

# ----------------------------------------
# Prediction Button
# ----------------------------------------
if st.button("Predict COE Premium"):

    # Create input DataFrame
    df_input = pd.DataFrame({
        "bidding_no": [bidding_no],
        "quota": [quota],
        "bids_success": [bids_success],
        "bids_received": [bids_received],
        "year": [year],
        "month_num": [month],
        "vehicle_class": [vehicle_class]
    })

    # One-hot encode vehicle class
    df_input = pd.get_dummies(
        df_input,
        columns=["vehicle_class"]
    )

    # Match model training columns
    df_input = df_input.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    # Predict
    prediction = model.predict(df_input)[0]

    st.success(f"Predicted COE Premium: S${prediction:,.2f}")

st.divider()