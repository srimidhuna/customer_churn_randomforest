APP LINK: https://customerchurnrandomforest-inenuyonyynu9lmcfqjybw.streamlit.app/

Telecom Customer Churn Prediction
📌 Project Overview

This project predicts whether a telecom customer is likely to churn (leave the service) using customer attributes and service usage patterns. We use the Telco Customer Churn Dataset from Kaggle
.

The primary objective is to:

Train a Random Forest Classifier.

Identify feature importance.

Predict churn for a sample customer profile.

📂 Dataset

Source: Telco Customer Churn - Kaggle

Key Features used in this project:

MonthlyCharges: The amount charged to the customer monthly.

Tenure: Number of months the customer has stayed with the company.

SupportCalls: Number of support calls made by the customer.

Contract: Type of contract (Month-to-month, One year, Two year).

Churn: Whether the customer left the company (Target: 0 = No, 1 = Yes).

⚙️ Steps Performed

Data Loading & Cleaning

Loaded the dataset from CSV.

Selected relevant columns: MonthlyCharges, Tenure, SupportCalls, Contract, Churn.

Encoded categorical variables (Contract).

Model Training

Split data into train and test sets.

Trained a Random Forest Classifier.

Model Evaluation

Evaluated with accuracy, precision, recall, and F1-score.

Extracted feature importance to understand key churn drivers.

Prediction Example
Predicted churn for the following customer profile:

MonthlyCharges = 70

Tenure = 8

SupportCalls = 4

Contract = Month-to-month

📊 Results
🔑 Feature Importance (example output)

Tenure

Contract

MonthlyCharges

SupportCalls

🧾 Sample Prediction

For a customer with:

MonthlyCharges = 70

Tenure = 8

SupportCalls = 4

Contract = Month-to-month

➡️ Predicted Churn = Yes (1)

🛠️ Tech Stack

Python 3

Libraries: pandas, numpy, scikit-learn, matplotlib

🚀 How to Run

Clone this repository:

git clone https://github.com/srimidhuna/customer_churn_randomforest.git
cd churn-prediction


Install dependencies:

pip install -r requirements.txt


Run the training script:

python train.py

📌 Future Work

Hyperparameter tuning for Random Forest.

Try other models (XGBoost, Logistic Regression).

Add more features like InternetService, PaymentMethod.
