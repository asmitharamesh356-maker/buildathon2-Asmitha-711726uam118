
import streamlit as st

# Application title
st.title("BMI Calculator")
st.write("Find out your Body Mass Index in seconds!")

# Get user's name
name = st.text_input("Your name")

# Create two columns for height and weight
col1, col2 = st.columns(2)

height_cm = col1.number_input(
    "Height (cm)",
    min_value=100,
    max_value=250,
    value=170
)

weight_kg = col2.number_input(
    "Weight (kg)",
    min_value=20,
    max_value=200,
    value=65
)

# BMI calculation button
if st.button("Calculate my BMI"):

    # Calculate BMI
    bmi = weight_kg / (height_cm / 100) ** 2

    st.write(f"{name}, your BMI is {bmi:.1f}")

    # Check BMI category
    if bmi < 18.5:
        category = "Underweight"
        tip = "Add healthy calories: nuts, milk, eggs."
        st.warning(f"{name}, your BMI is {bmi:.1f}: {category}")

    elif bmi < 25:
        category = "Normal"
        tip = "Great! Keep up the activity and balanced food."
        st.success(f"{name}, your BMI is {bmi:.1f}: {category}")
        st.balloons()

    elif bmi < 30:
        category = "Overweight"
        tip = "Try a 30-minute walk every day."
        st.warning(f"{name}, your BMI is {bmi:.1f}: {category}")

    else:
        category = "Obese"
        tip = "Talk to a doctor about a healthy plan."
        st.error(f"{name}, your BMI is {bmi:.1f}: {category}")

    # Display BMI metrics
    m1, m2 = st.columns(2)

    m1.metric("BMI", f"{bmi:.1f}")
    m2.metric("Category", category)

    # Display health tip
    st.info(f"Tip: {tip}")

# Session state counter
if "count" not in st.session_state:
    st.session_state.count = 0

# Add counter button
if st.button("Add 1"):
    st.session_state.count += 1

# Display counter
st.write("Count:", st.session_state.count)
