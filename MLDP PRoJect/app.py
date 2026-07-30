import streamlit as st

# ----------------------------------------
# Page Configuration
# ----------------------------------------
st.set_page_config(
    page_title="PawMatch AI",
    page_icon="🐾",
    layout="centered"
)

# ----------------------------------------
# Title
# ----------------------------------------
st.title("🐾 PawMatch AI")
st.subheader("Predict Animal Adoption Outcomes")
st.write(
    "This application uses Machine Learning to predict whether an animal is likely to be adopted based on its characteristics."
)

st.divider()

# ----------------------------------------
# Sidebar
# ----------------------------------------
st.sidebar.header("About")

st.sidebar.write("""
**PawMatch AI** is a Machine Learning application developed for the MLDP project.

The model predicts whether an animal is likely to be adopted using information such as:

- Animal Type
- Breed
- Colour
- Sex
- Age
- Date Features
""")

# ----------------------------------------
# Input Section
# ----------------------------------------
st.header("Animal Information")

animal_type = st.selectbox(
    "Animal Type",
    ["Dog", "Cat", "Bird", "Livestock", "Other"]
)

breed = st.text_input("Breed")

colour = st.text_input("Colour")

sex = st.selectbox(
    "Sex",
    [
        "Intact Male",
        "Intact Female",
        "Neutered Male",
        "Spayed Female",
        "Unknown"
    ]
)

age = st.number_input(
    "Age (Months)",
    min_value=0,
    max_value=500,
    value=12
)

outcome_month = st.selectbox(
    "Outcome Month",
    list(range(1, 13))
)

outcome_day = st.slider(
    "Outcome Day",
    1,
    31,
    1
)

day_of_week = st.selectbox(
    "Day of Week",
    [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]
)

st.divider()

# ----------------------------------------
# Prediction Button
# ----------------------------------------
if st.button("Predict Adoption"):

    st.info("Machine Learning model coming soon!")

    # Temporary output
    st.success("Prediction feature is currently under development.")

    st.progress(80)

    st.metric(
        label="Adoption Probability",
        value="80%"
    )

st.divider()

st.caption("Temasek Polytechnic | MLDP Project | PawMatch AI")