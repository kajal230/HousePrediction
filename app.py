
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("house_price_model.pkl")

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 California House Price Prediction")
st.write("Enter the housing details to predict the median house value.")

st.subheader("Enter House Details")

longitude = st.number_input("Longitude", value=-118.0, format="%.4f")
latitude = st.number_input("Latitude", value=34.0, format="%.4f")

housing_median_age = st.number_input(
    "Housing Median Age", min_value=0.0, value=20.0
)

total_rooms = st.number_input(
    "Total Rooms", min_value=0.0, value=2000.0
)

total_bedrooms = st.number_input(
    "Total Bedrooms", min_value=0.0, value=400.0
)

population = st.number_input(
    "Population", min_value=0.0, value=1000.0
)

households = st.number_input(
    "Households", min_value=0.0, value=300.0
)

median_income = st.number_input(
    "Median Income", min_value=0.0, value=3.5
)

ocean_proximity = st.selectbox(
    "Ocean Proximity (encoded value)",
    [0, 1, 2, 3, 4]
)

if st.button("Predict House Price"):

    input_data = pd.DataFrame([{
        "longitude": longitude,
        "latitude": latitude,
        "housing_median_age": housing_median_age,
        "total_rooms": total_rooms,
        "total_bedrooms": total_bedrooms,
        "population": population,
        "households": households,
        "median_income": median_income,
        "ocean_proximity": ocean_proximity
    }])

    prediction = model.predict(input_data)[0]

    st.success(
        f"Predicted Median House Value: ${prediction:,.2f}"
    )
