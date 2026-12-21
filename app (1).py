
import streamlit as st
import pandas as pd
import joblib

# Load trained AI model and information
model = joblib.load("concrete_ai_model.pkl")
info = joblib.load("concrete_ai_info.pkl")

st.set_page_config(
    page_title="Concrete AI",
    page_icon="🏗️",
    layout="centered"
)

st.title("🏗️ Concrete AI")
st.subheader("Concrete Strength Prediction System")

st.write(
    "Enter concrete mix proportions to estimate "
    "compressive strength using Artificial Intelligence."
)

st.info("All material quantities must be entered in kg/m³.")

# Input fields
with st.form("concrete_form"):

    st.header("Concrete Mix Proportions")

    cement = st.number_input("Cement (kg/m³)", min_value=0.0, value=350.0)
    slag = st.number_input("Blast Furnace Slag (kg/m³)", min_value=0.0, value=0.0)
    flyash = st.number_input("Fly Ash (kg/m³)", min_value=0.0, value=0.0)
    water = st.number_input("Water (kg/m³)", min_value=0.0, value=175.0)
    superplasticizer = st.number_input("Superplasticizer (kg/m³)", min_value=0.0, value=5.0)
    coarse = st.number_input("Coarse Aggregate (kg/m³)", min_value=0.0, value=1000.0)
    fine = st.number_input("Fine Aggregate (kg/m³)", min_value=0.0, value=700.0)
    age = st.number_input("Age (days)", min_value=1, value=28)

    submitted = st.form_submit_button("Predict Concrete Strength")

if submitted:

    mix = {
        "Cement": cement,
        "Blast Furnace Slag": slag,
        "Fly Ash": flyash,
        "Water": water,
        "Superplasticizer": superplasticizer,
        "Coarse Aggregate": coarse,
        "Fine Aggregate": fine,
        "Age": age
    }

    errors = []

    for column in info["columns"]:
        value = mix[column]
        minimum = info["minimum"][column]
        maximum = info["maximum"][column]

        if value < minimum or value > maximum:
            errors.append(
                f"{column}: entered {value}; "
                f"training range is {minimum} to {maximum}"
            )

    if errors:
        st.error(
            "Prediction stopped because some inputs "
            "are outside the model's training ranges."
        )
        for error in errors:
            st.warning(error)

    else:
        input_data = pd.DataFrame([mix])
        prediction = model.predict(input_data)[0]

        st.success("Prediction completed!")

        st.metric(
            "Estimated Compressive Strength",
            f"{prediction:.2f} MPa"
        )

        st.caption(
            "Experimental AI estimate only. "
            "This is not a certified concrete grade."
        )

st.divider()

st.caption(
    "Developed as an educational Civil Engineering AI project. "
    "Laboratory testing and proper mix design are essential."
)
