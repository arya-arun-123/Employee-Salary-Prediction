# EMPLOYEE ANNUAL SALARY PREDICTION MODEL
----------------------------------------------------------------------------------------------------------------------------------------------------------------------
## Objective
- A Machine Learning Project which predicts the annual salary of an employee based on their age, gender, job title, education level and years of experience.
- The project includes Exploratory Data Analysis (EDA), data preprocessing, model training, model evaluation, and deployment using Streamlit.
-----------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Project Structure

```
Employee-Salary-Prediction/

├── app.py
├── README.md
├── requirements.txt
│
├── data/
│   └── Salary_Data.csv
│
├── models/
│   ├── Employee_Salary_Prediction_Model.pkl
│   ├── encoder.pkl
│   └── Scaler.pkl
│
└── notebooks/
    └── Employee_Salary_Prediction.ipynb
```

## Dataset Information

The dataset contains the following features:

| Feature | Description |
|--------|--------|
| Age | Age of the employee |
| Gender | Gender of the employee |
| Education Level | Highest education qualification |
| Job Title | Employee's job role |
| Years of Experience | Total years of work experience |
| Salary | Annual salary (Target Variable) |

-----------------------------------------------------------------------
## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-Learn
- Streamlit
- SciPy
- Joblib
-------------------------------------------------------------
## Data Preprocessing

The following preprocessing steps were performed:

- Missing value handling
- Duplicate removal
- Outlier analysis using the IQR method
- Train-Test Split
- One Hot Encoding
- Feature Scaling using StandardScaler

---

## Machine Learning Models Used

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

---

## Model Performance

| Model | R² Score |
|------|------|
| Linear Regression | 0.854 |
| Decision Tree Regression | 0.858 |
| Random Forest Regression | 0.913 |

Random Forest Regressor achieved the best performance and was selected for deployment.

---

## Streamlit Application

The Streamlit application allows users to:

- Enter employee details.
- Predict the annual salary.
- View the predicted salary instantly.

Run the application using:

```bash
streamlit run app.py
```

---

## Installation

Clone the repository:

```bash
git clone <https://github.com/arya-arun-123/Employee-Salary-Prediction.git>
```

Navigate to the project directory:

```bash
cd Employee-Salary-Prediction
```
Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---
