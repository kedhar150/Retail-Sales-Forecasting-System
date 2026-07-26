import streamlit as st
import joblib
import pandas as pd

model = joblib.load("../models/random_forest_model.pkl")

st.title("Retail Sales Forecasting System")

store = st.number_input("Store", 1, 45)
holiday = st.selectbox("Holiday Flag", [0, 1])
temperature = st.number_input("Temperature")
fuel_price = st.number_input("Fuel Price")
cpi = st.number_input("CPI")
unemployment = st.number_input("Unemployment")
year = st.number_input("Year", 2010, 2012)
month = st.number_input("Month", 1, 12)
day = st.number_input("Day", 1, 31)

if st.button("Predict"):

    input_data = pd.DataFrame(
        {
            "Store": [store],
            "Holiday_Flag": [holiday],
            "Temperature": [temperature],
            "Fuel_Price": [fuel_price],
            "CPI": [cpi],
            "Unemployment": [unemployment],
            "Year": [year],
            "Month": [month],
            "Day": [day],
        }
    )

    prediction = model.predict(input_data)

    st.success(f"Predicted Weekly Sales: ${prediction[0]:,.2f}")
