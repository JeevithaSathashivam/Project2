
import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("aircraft_fuel_model.pkl")

st.title("Aircraft Fuel Consumption Estimation")

# Input values
speed = st.number_input("Aircraft Speed (km/h)", value=750.0)
altitude = st.number_input("Altitude (m)", value=10000.0)
thrust = st.number_input("Engine Thrust (kN)", value=60.0)
weight = st.number_input("Aircraft Weight (kg)", value=60000.0)
temperature = st.number_input("Temperature (C)", value=-50.0)
wind = st.number_input("Wind Speed (km/h)", value=30.0)
duration = st.number_input("Flight Duration (hours)", value=2.0)

if st.button("Predict Fuel Consumption"):

    input_data = pd.DataFrame([{
        "aircraft_speed_kmh": speed,
        "altitude_m": altitude,
        "engine_thrust_kN": thrust,
        "aircraft_weight_kg": weight,
        "outside_temperature_C": temperature,
        "wind_speed_kmh": wind,
        "flight_duration_hours": duration
    }])

    prediction = model.predict(input_data)[0]

    st.success("Predicted Fuel Consumption")
    st.write(f"{prediction:.2f} kg")
