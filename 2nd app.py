import streamlit as st
import math

st.set_page_config(page_title="Scientific Calculator", page_icon="🧮")

st.title("🧮 Scientific Calculator")

# Number input
num = st.number_input("Enter a number", value=0.0)

# Scientific operations
operation = st.selectbox(
    "Select Operation",
    [
        "Square",
        "Square Root",
        "Cube",
        "Cube Root",
        "Sine (sin)",
        "Cosine (cos)",
        "Tangent (tan)",
        "Log (base 10)",
        "Natural Log (ln)",
        "Exponential (e^x)"
    ]
)

# Calculate
if st.button("Calculate"):
    result = None

    try:
        if operation == "Square":
            result = num ** 2
        elif operation == "Square Root":
            result = math.sqrt(num)
        elif operation == "Cube":
            result = num ** 3
        elif operation == "Cube Root":
            result = num ** (1 / 3)
        elif operation == "Sine (sin)":
            result = math.sin(math.radians(num))
        elif operation == "Cosine (cos)":
            result = math.cos(math.radians(num))
        elif operation == "Tangent (tan)":
            result = math.tan(math.radians(num))
        elif operation == "Log (base 10)":
            result = math.log10(num)
        elif operation == "Natural Log (ln)":
            result = math.log(num)
        elif operation == "Exponential (e^x)":
            result = math.exp(num)

        st.success(f"Result: {result}")

    except Exception as e:
        st.error(f"Error: {e}")
