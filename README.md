# 🔮 Customer Churn Prediction Platform

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green)
![Scikit-Learn](https://img.shields.io/badge/sklearn-1.3-orange)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)

A production-grade Machine Learning system that predicts whether a bank customer is likely to leave (churn). This project demonstrates **End-to-End MLOps** principles, moving beyond a simple notebook to a deployable, scalable application.

---

## 🏗️ Architecture

The system mimics a real-world microservice architecture:

```mermaid
graph LR
    A[User / Client] -->|HTTP POST| B(Streamlit Dashboard)
    B -->|REST API| C(FastAPI Backend)
    C -->|Inference| D[Random Forest Model]
    E[Data Pipeline] -->|Training| D
```

## 🚀 Key Features

*   **RESTful API Serving:** High-performance inference using **FastAPI** with Pydantic validation.
*   **Interactive Dashboard:** A user-friendly **Streamlit** UI for business stakeholders to test scenarios.
*   **Reproducible ML Pipeline:** Automated synthetic data generation and model training scripts.
*   **Robust Preprocessing:** `scikit-learn` Pipelines handle scaling and One-Hot Encoding automatically to prevent data leakage.
*   **Container Ready:** Includes a `Dockerfile` for consistent deployment across environments.

## 🛠️ Tech Stack

*   **Model:** Random Forest Classifier (Scikit-learn)
*   **API:** FastAPI, Uvicorn
*   **Frontend:** Streamlit
*   **Data Processing:** Pandas, Numpy
*   **Serialization:** Joblib

---

## 💻 Quick Start

### 1. Installation
Clone the repo and install dependencies:
```bash
git clone https://github.com/YOUR_USERNAME/churn-prediction-platform.git
cd churn-prediction-platform

# Create virtual environment
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 2. Build the Pipeline
Generate data and train the model locally:
```bash
# Generate 1000 rows of synthetic customer data
python -m src.data.make_dataset

# Train and save the model artifact (models/churn_model.joblib)
python -m src.models.train_model
```

### 3. Run the Application
You need two terminals to run the full stack.

**Terminal 1 (Backend API):**
```bash
uvicorn src.api.main:app --reload
# API is live at http://127.0.0.1:8000
# Docs are at http://127.0.0.1:8000/docs
```

**Terminal 2 (Frontend Dashboard):**
```bash
streamlit run src/dashboard.py
# Dashboard will open at http://localhost:8501
```

---

## 🧪 Testing

Run the unit tests to ensure the API is functioning correctly:
```bash
pytest
```

## 🐳 Docker Support

Build and run the containerized application:
```bash
docker build -t churn-api .
docker run -p 8000:8000 churn-api
```