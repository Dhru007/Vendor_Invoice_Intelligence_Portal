# 📑 Vendor Invoice Intelligence Portal

An AI-powered Vendor Invoice Intelligence Portal that automates invoice validation and freight cost prediction using Machine Learning. The system helps organizations identify suspicious invoices and estimate freight costs to improve operational efficiency and reduce manual verification.

---

# 🚀 Features

- 📄 Vendor invoice analysis
- 🚩 Invoice fraud/suspicious flag prediction
- 🚚 Freight cost prediction
- 🤖 Machine Learning powered predictions
- 📊 Interactive Streamlit dashboard
- ⚡ Fast real-time inference
- 📁 Modular project architecture
- 📈 Model training and evaluation scripts

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Streamlit | Frontend UI |
| Scikit-learn | Machine Learning |
| Pandas | Data Processing |
| NumPy | Numerical Computing |
| Joblib/Pickle | Model Serialization |
| Jupyter Notebook | Model Development |

---

# 📂 Project Structure

```
Vendor_Invoice_Intelligence_Portal/
│
├── app.py
├── .gitignore
│
├── freight_cost_prediction/
│   ├── data_preprocessing.py
│   ├── train.py
│   └── model_evaluation.py
│
├── invoice_flagging/
│   ├── data_preprocessing.py
│   ├── train.py
│   ├── test.py
│   └── modeling_evaluation.py
│
├── inference/
│   ├── predict_freight.py
│   └── predict_invoice_flag.py
│
└── notebooks/
    ├── invoice_flagging.ipynb
    └── notebook_1.ipynb
```

---

# 🎯 Project Objectives

The project provides two AI-powered functionalities:

### 1. Invoice Flag Prediction
- Detects suspicious or potentially fraudulent invoices.
- Helps finance teams prioritize manual review.
- Reduces financial risk through automated validation.

### 2. Freight Cost Prediction
- Predicts transportation costs based on shipment details.
- Assists in budgeting and logistics planning.
- Improves cost estimation accuracy.

---

# ⚙️ Installation

## Clone the Repository

```bash
git clone https://github.com/yourusername/Vendor_Invoice_Intelligence_Portal.git

cd Vendor_Invoice_Intelligence_Portal
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

Launch the Streamlit application:

```bash
streamlit run app.py
```

The application will be available at:

```
http://localhost:8501
```

---

# 🧠 Machine Learning Workflow

```
Invoice Dataset
        │
        ▼
Data Preprocessing
        │
        ▼
Feature Engineering
        │
        ▼
Model Training
        │
        ▼
Model Evaluation
        │
        ▼
Saved Model
        │
        ▼
Prediction API
        │
        ▼
Streamlit Dashboard
```

---

# 📊 Model Pipeline

## Invoice Flagging

- Data Cleaning
- Missing Value Handling
- Feature Encoding
- Model Training
- Performance Evaluation
- Prediction

---

## Freight Cost Prediction

- Data Preprocessing
- Feature Selection
- Regression Model Training
- Model Evaluation
- Cost Prediction

---

# 📈 Evaluation Metrics

### Classification (Invoice Flagging)

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

### Regression (Freight Cost)

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

---

# 📌 How It Works

1. Load historical invoice data.
2. Preprocess and clean the dataset.
3. Train ML models.
4. Save trained models.
5. User enters invoice details.
6. Model predicts:
   - Whether the invoice should be flagged.
   - Estimated freight cost.
7. Results are displayed on the Streamlit dashboard.

---

# 💻 Running Model Training

### Train Invoice Flagging Model

```bash
python invoice_flagging/train.py
```

### Evaluate Invoice Flagging Model

```bash
python invoice_flagging/modeling_evaluation.py
```

### Train Freight Cost Model

```bash
python freight_cost_prediction/train.py
```

### Evaluate Freight Cost Model

```bash
python freight_cost_prediction/model_evaluation.py
```

---

# 📷 Application Features

- Clean and interactive Streamlit interface
- Real-time predictions
- Easy model retraining
- Separate inference modules
- Modular codebase for scalability

---

# 🚀 Future Enhancements

- Deep Learning models
- XGBoost/CatBoost integration
- Explainable AI (SHAP)
- Invoice OCR using Tesseract
- PDF invoice upload
- REST API using FastAPI
- Docker support
- Cloud deployment (AWS, Azure, GCP)
- Database integration
- User authentication

---

# 👨‍💻 Author

**Dhruv**

B.Tech – Artificial Intelligence & Data Science

Skills:
- Machine Learning
- Deep Learning
- Generative AI
- Python
- Streamlit
- Scikit-learn

GitHub:
https://github.com/Dhru007

LinkedIn:
(Add your LinkedIn profile link)

---

# 📜 License

This project is licensed under the MIT License.

---

## ⭐ If you found this project useful, please consider giving it a Star on GitHub!
