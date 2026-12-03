# ConnectTel – Customer Churn Prediction and Retention Analytics

## Project Overview

ConnectTel is a Customer Churn Prediction and Retention Analytics project that uses Machine Learning and Power BI to identify customers who are likely to leave a telecom service.

The project combines predictive modelling, customer behaviour analysis, SHAP-based model explanations, and an interactive Power BI dashboard to support data-driven customer retention decisions.

## Problem Statement

Customer churn is a major challenge for telecommunications companies. Identifying customers who are likely to discontinue their services can help businesses understand churn patterns and plan retention strategies.

This project aims to:
- Predict whether a customer is likely to churn.
- Identify important factors influencing customer churn.
- Analyse customer behaviour and churn patterns.
- Provide insights through an interactive dashboard.
- Display illustrative retention recommendations.

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Matplotlib
- SHAP
- Streamlit
- Power BI

## Machine Learning Approach

- Performed data cleaning and exploratory data analysis.
- Handled missing values and categorical variables.
- Applied preprocessing using a machine learning pipeline.
- Compared multiple classification algorithms.
- Tuned Logistic Regression using cross-validation.
- Selected a classification threshold using training data.
- Used SHAP to explain model predictions.

## Model Performance

The final Logistic Regression model achieved the following test results:

| Metric | Score |
|---|---:|
| Accuracy | 75.44% |
| Precision | 52.61% |
| Recall | 75.40% |
| F1 Score | 61.98% |
| ROC-AUC | 84.08% |

## Streamlit Application

The Streamlit application allows users to:
- Enter customer information.
- Predict customer churn probability.
- View customer risk categories.
- Understand important prediction factors using SHAP.
- View illustrative retention suggestions.

## Power BI Dashboard

The project includes a two-page interactive Power BI dashboard:

**Page 1 – Customer Churn Overview**
- Total customers
- Churned customers
- Churn rate
- Retained customers
- Churn analysis by contract, payment method, internet service, and senior citizen status

**Page 2 – Customer Behaviour Analysis**
- Churn by online security
- Churn by tech support
- Churn by dependents
- Average tenure comparison between churned and retained customers

Interactive slicers allow users to explore customer segments.

## Project Structure
## Project Screenshots

### Power BI Dashboard

**Customer Churn Overview**

![Power BI Overview](screenshots/powerbi_overview.png)

**Customer Behaviour Analysis**

![Power BI Behaviour](screenshots/powerbi_behaviour.png)

### Streamlit Application

**Customer Inputs**

![Streamlit Inputs](screenshots/streamlit_inputs.png)

**Additional Customer Inputs**

![Additional Inputs](screenshots/streamlit_additional_inputs.png)

**Churn Prediction and Retention Recommendations**

![Churn Prediction](screenshots/streamlit_prediction_and_retention_recommendations.png)

**SHAP Model Explanation**

![SHAP Explanation](screenshots/shap_explanation.png)
```text
customer_churn_prediction/
│
├── app.py
├── customer_churn_model.pkl
├── shap_background.pkl
├── ConnectTel_Churn_Dashboard.py
├── ConnectTel_Customer_Churn_Dashboard-1.pbix
├── requirements.txt
├── README.md
│
└── screenshots/
```

## How to Run the Application

1. Clone or download this repository.
2. Install the required Python libraries:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit application:

```bash
streamlit run app.py
```

4. Open the local URL displayed in the terminal.

## Limitations

- Model predictions are not guaranteed to identify every customer who will churn.
- Risk categories are project-defined.
- Retention suggestions are illustrative and have not been evaluated through real campaigns.
- The model is developed for learning and demonstration purposes, not production deployment.

## Conclusion

This project demonstrates the application of Machine Learning, explainable AI, Streamlit, and Power BI to a real-world business problem.

It combines predictive analytics with customer behaviour insights to support better understanding of telecom customer churn.
