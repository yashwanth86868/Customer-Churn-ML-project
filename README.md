
# Customer Churn Prediction using Machine Learning

## Project Overview

Customer Churn Prediction is a Machine Learning application that predicts whether a customer is likely to leave a service or continue using it.

The application uses a Gradient Boosting Classifier and provides an interactive dashboard built with Streamlit.

## Problem Statement

Customer churn is an important challenge for businesses. Identifying customers who are likely to leave helps organizations take proactive customer retention measures.

This project uses customer information and billing details to predict churn.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Gradient Boosting Classifier
- Streamlit
- Joblib
- Pytest
- Git and GitHub
- GitHub Actions (CI)

## Features

- Customer information input
- Customer churn prediction
- Churn probability calculation
- Customer risk classification
- Prediction history
- Analytics dashboard
- CSV download of prediction history
- Automated unit testing

## Project Structure

```text
Customer-Churn-Prediction/
│
├── app.py
├── final_gb_classifier.pkl
├── requirements.txt
├── README.md
│
├── tests/
│   └── test_app.py
│
└── .github/
    └── workflows/
        └── python-tests.yml
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd Customer-Churn-Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

The Streamlit application will open in your browser.

## Run Unit Tests

```bash
pytest -v
```

## CI/CD Pipeline

GitHub Actions is used to automate testing whenever code is pushed to the main branch or a pull request is created.

The workflow:

1. Checks out the repository.
2. Sets up Python.
3. Installs dependencies.
4. Runs Pytest unit tests.

## Machine Learning Model

The application uses a trained Gradient Boosting Classifier saved using Joblib.

The model predicts whether a customer is likely to churn or stay.

## Future Improvements

- Add REST API using FastAPI.
- Add database integration.
- Improve model evaluation and monitoring.
- Add persistent prediction history.
- Implement automated model retraining.

## Author

Yashwanth

**Project:** Customer Churn Prediction using Machine Learning
