import streamlit as st


# Title of the page
st.title("Employee Salary Prediction")
# Description of the page
st.markdown("***Predicting Employee's Annual salary by their age, gender, education, job title and experience***")
# Getting input from user
age = st.number_input(
    "Age",
    min_value = 18,
    max_value = 70,
    value = 20 # Default value when lodaing initially
)

gender = st.selectbox(
    "Gender",
    ['Male',"Female"]
)

education = st.selectbox(
    "Education Level",
    ["Bachelor's","Master's","PhD","Bachelor's Degree","Master's Degree","High School"]
)

import pandas as pd
df = pd.read_csv("data/salary_data.csv")
job_titles = sorted(df["Job Title"].dropna().unique())
job = st.selectbox(
    "Job Title",
    job_titles
)

Experience = st.number_input(
    "Years of Experience",
    min_value = 0.0,
    max_value = 50.0,
    value = 1.0,
    step = 0.5
)



# Model Loading
import joblib
model = joblib.load("models/Employee_Salary_Prediction_Model.pkl")
encoder = joblib.load("models/encoder.pkl")
scaler = joblib.load("models/Scaler.pkl")

if age - Experience < 18:
    st.error("Invalid input! Years of Experience is too high for the given age.")

if st.button("Predict Employee Salary"):
    input_df = pd.DataFrame({
        "Age": [age],
        "Gender": [gender],
        "Education Level":[education],
        "Job Title": [job],
        "Years of Experience":[Experience]
    })


    # Categorical Columns
    cat_cols = ["Gender", "Education Level", "Job Title"]
    # Encoding Categorical columns
    input_cat = encoder.transform(input_df[cat_cols])
    



    # Numerical Columns
    num_cols = ["Age","Years of Experience"]
    # Scaling Numerical Columns
    input_num = scaler.transform(input_df[num_cols])


    # Combining the numerical and categorical columns
    from scipy.sparse import hstack
    # Combine
    final_input = hstack([input_cat, input_num])

    


    # Prediction using the model
    prediction = model.predict(final_input)
    # Display prediction
    st.success(f"Predicted Employee's Annual Salary is :   $ {prediction[0]:,.2f}")
