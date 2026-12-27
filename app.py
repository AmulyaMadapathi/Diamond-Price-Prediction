
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Diamond Price Prediction",
    page_icon="💎",
    layout="centered"
)

# Load the trained model
@st.cache_resource
def load_model():
    model_path = Path(__file__).parent / "diamond_price_model.pkl"
    return joblib.load(model_path)

model = load_model()

# Application title
st.title("💎 Diamond Price Prediction")

st.write(
    "Enter the diamond characteristics below "
    "to estimate its price using Machine Learning."
)

st.divider()

# Collect user inputs
col1, col2 = st.columns(2)

with col1:
    carat = st.number_input(
        "Carat Weight", min_value=0.01,
        value=1.0, step=0.01
    )

    cut = st.selectbox(
        "Cut",
        ["Fair", "Good", "Very Good", "Premium", "Ideal"],
        index=4
    )

    color = st.selectbox(
        "Color",
        ["D", "E", "F", "G", "H", "I", "J"],
        index=3
    )

    clarity = st.selectbox(
        "Clarity",
        ["I1", "SI2", "SI1", "VS2", "VS1",
         "VVS2", "VVS1", "IF"],
        index=3
    )

    depth = st.number_input(
        "Depth (%)", min_value=0.01,
        max_value=100.0, value=61.5
    )

with col2:
    table = st.number_input(
        "Table (%)", min_value=0.01,
        max_value=100.0, value=57.0
    )

    x = st.number_input(
        "Length (mm)", min_value=0.01,
        value=6.40, step=0.01
    )

    y = st.number_input(
        "Width (mm)", min_value=0.01,
        value=6.42, step=0.01
    )

    z = st.number_input(
        "Height (mm)", min_value=0.01,
        value=3.94, step=0.01
    )

st.divider()

# Predict diamond price
if st.button("Predict Diamond Price", use_container_width=True):

    input_data = pd.DataFrame({
        "carat": [carat],
        "cut": [cut],
        "color": [color],
        "clarity": [clarity],
        "depth": [depth],
        "table": [table],
        "x": [x],
        "y": [y],
        "z": [z]
    })

    prediction = model.predict(input_data)[0]

    st.success("Prediction completed successfully!")

    st.metric(
        label="Estimated Diamond Price",
        value=f"${prediction:,.2f}"
    )

    with st.expander("View Diamond Characteristics"):
        st.dataframe(input_data, hide_index=True)

st.divider()

st.caption(
    "Powered by XGBoost Machine Learning Model"
)

st.caption(
    "Predictions are estimates based on the training dataset "
    "and may differ from current market prices."
)
