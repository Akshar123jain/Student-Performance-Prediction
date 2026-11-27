
import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="centered"
)

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("student_model.pkl")

model = load_model()

# Title
st.title("🎓 Student Performance Prediction")

st.write(
    "Predict your exam score based on your study hours "
    "using Machine Learning."
)

st.divider()

# User input
st.subheader("Enter Student Details")

hours = st.slider(
    "Select Study Hours",
    min_value=1,
    max_value=10,
    value=5
)

# Prediction button
if st.button("Predict Exam Score", type="primary"):

    # Prepare input
    input_data = pd.DataFrame({
        "Study_Hours": [hours]
    })

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Display result
    st.success("Prediction Completed!")

    st.metric(
        label="Predicted Exam Score",
        value=f"{prediction:.2f} / 100"
    )

    st.info(
        f"Student studies for {hours} hours daily."
    )

st.divider()

# Display dataset
st.subheader("Student Dataset")

data = pd.read_csv("student_data.csv")

st.dataframe(data, use_container_width=True)

# Display graph
st.subheader("Study Hours vs Exam Score")

fig, ax = plt.subplots()

ax.scatter(
    data["Study_Hours"],
    data["Exam_Score"]
)

ax.set_xlabel("Study Hours")
ax.set_ylabel("Exam Score")
ax.set_title("Student Performance Analysis")

st.pyplot(fig)

st.caption(
    "Developed using Python, Streamlit and Linear Regression."
)
