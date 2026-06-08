# Customer Churn Prediction Web App

An end-to-end Machine Learning project that predicts customer churn and estimates customer lifetime (tenure) using a web-based interface.

---

## Project Overview

This project analyzes telecom customer data to:

- Predict whether a customer will churn (Classification)
- Estimate expected customer tenure (Regression)

The model is deployed using Flask, allowing real-time predictions via a user-friendly interface.

---

## Problem Statement

Customer churn is a critical issue for telecom companies. Retaining customers is more cost-effective than acquiring new ones.

This project helps businesses:
- Identify customers at risk of leaving
- Take proactive retention actions
- Understand customer behavior patterns

---

## Tech Stack

- Python
- Pandas, NumPy
- Scikit-learn
- Flask (Web Framework)
- HTML & CSS

---

## Project Structure

Churn analysis/
│
├── app/
│ ├── app.py
│ └── templates/
│ └── index.html
│
├── models/
│ ├── model.pkl
│ ├── reg_model.pkl
│ └── columns.pkl
│
├── notebooks/
│ └── churn_analysis.ipynb
│
├── README.md
└── requirements.tx



---

## Machine Learning Models

### Classification Model
- Algorithm: Random Forest Classifier
- Output: Churn (Yes / No)
- Metric: Accuracy, ROC-AUC

### Regression Model
- Algorithm: Random Forest Regressor
- Output: Expected Tenure (months)

---

## Workflow

1. Data Cleaning & Preprocessing
2. Exploratory Data Analysis (EDA)
3. Feature Engineering (One-Hot Encoding)
4. Model Training (Classification + Regression)
5. Model Evaluation
6. Model Saving (Pickle)
7. Flask App Integration
8. User Interface Development

---

## Web Application Features

- Input customer details
- Predict churn risk
- Display churn probability
- Estimate customer lifetime (tenure)

---

## Sample Output

- **Customer will churn ❌**
- **Churn Risk: 78%**
- **Expected Tenure: 6.2 months**

---

## How to Run the Project

### 1. Clone repository
```bash
git clone https://github.com/your-username/churn-prediction.git
cd churn-prediction
