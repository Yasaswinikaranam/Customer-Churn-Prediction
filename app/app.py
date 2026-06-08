from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load models and columns
clf = pickle.load(open("C:/Users/yaswi/OneDrive/Documents/Self Projects/Churn analysis/models/model.pkl", "rb"))
reg = pickle.load(open("C:/Users/yaswi/OneDrive/Documents/Self Projects/Churn analysis/models/reg_model.pkl", "rb"))
columns = pickle.load(open("C:/Users/yaswi/OneDrive/Documents/Self Projects/Churn analysis/models/columns.pkl", "rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    data = request.form.to_dict()

    # Numeric conversions
    data['tenure'] = float(data['tenure'])
    data['MonthlyCharges'] = float(data['MonthlyCharges'])
    data['TotalCharges'] = float(data['TotalCharges'])

    # SeniorCitizen conversion
    if data['SeniorCitizen'] == "Yes":
        data['SeniorCitizen'] = 1
    else:
        data['SeniorCitizen'] = 0

    # Convert to dataframe
    df = pd.DataFrame([data])

    # One-hot encoding
    df = pd.get_dummies(df)

    # Match training columns
    df = df.reindex(columns=columns, fill_value=0)

    # Classification prediction
    churn_pred = clf.predict(df)[0]

    # Probability
    churn_prob = clf.predict_proba(df)[0][1]

    # Regression prediction
    tenure_pred = reg.predict(df)[0]

    # Text outputs
    if churn_pred == 1:
        prediction_text = f"Customer Will Churn ❌ (Risk: {churn_prob*100:.2f}%)"
    else:
        prediction_text = f"Customer Will Stay ✅ (Risk: {churn_prob*100:.2f}%)"

    tenure_text = f"Estimated Customer Lifetime: {tenure_pred:.1f} months"

    return render_template(
        "index.html",
        prediction_text=prediction_text,
        tenure_text=tenure_text
    )

if __name__ == "__main__":
    app.run(debug=True)