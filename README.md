# 📊 Customer Churn Prediction System



# 🚀 1. Project Overview

This project is an end-to-end **Machine Learning system** designed to predict **customer churn** for a telecom company.

👉 Customer churn = when a customer stops using a service.

The objective is to:
- Identify customers likely to leave
- Help companies improve customer retention
- Support business decision-making using AI

---

# 📂 2. Dataset Description

The dataset used is the **Telco Customer Churn dataset (OpenML)**.

### 📊 Dataset statistics:
- Total customers: **7043**
- Number of features: **19**
- Target variable: **Churn (Yes / No)**

### 🎯 Target distribution:
- No churn: **~73.5%**
- Churn: **~26.5%**

👉 This shows a **moderate class imbalance**, which is important in model evaluation.

---

# 🔧 3. Data Preprocessing

Several preprocessing steps were applied:

### ✔️ Data cleaning:
- Converted `Churn` → binary (0/1)
- Removed customer ID columns
- Converted `TotalCharges` to numeric

### ✔️ Feature types:
- Numerical features: 3
  - tenure
  - MonthlyCharges
  - TotalCharges

- Categorical features: 16
  - Gender, Contract, InternetService, PaymentMethod, etc.

### ✔️ Processing pipeline:
- Numerical:
  - Missing values → Median
  - Scaling → StandardScaler

- Categorical:
  - Missing values → Most frequent
  - Encoding → OneHotEncoder

---

# 🤖 4. Machine Learning Models

Two models were trained and compared:

## 1️⃣ Logistic Regression
- Used as baseline model
- Fast and interpretable

## 2️⃣ Random Forest Classifier
- Ensemble model
- Handles non-linearity
- Better performance

---

# 📊 5. Model Performance

## 🔹 Logistic Regression Results

- Accuracy: **80.8%**
- Precision: **66.4%**
- Recall: **55.9%**
- F1-score: **60.7%**
- ROC-AUC: **0.846**

### Confusion Matrix:
- True Negatives: 1162  
- False Positives: 132  
- False Negatives: 206  
- True Positives: 261  

👉 Good balance but misses some churned customers.

---

## 🔹 Random Forest Results

### Default model:
- Accuracy: **78.1%**
- Precision: **61.0%**
- Recall: **48.2%**
- F1-score: **53.8%**
- ROC-AUC: **0.824**

---

## 🔹 Tuned Random Forest (GridSearchCV)

### Best parameters:
- n_estimators: 200
- max_depth: 8
- min_samples_split: 5

### Performance:
- Accuracy: **80.0%**
- Precision: **67.2%**
- Recall: **47.8%**
- F1-score: **55.8%**
- ROC-AUC: **0.844**

---

# 🧪 6. Key Insights

### 📌 Important findings:
- Customers with **month-to-month contracts** churn more
- Higher **monthly charges → higher churn probability**
- Longer tenure → lower churn risk

---

# 🧠 7. Feature Importance (Random Forest)

Top influential features:
- Contract type
- Tenure
- Monthly charges
- Internet service type
- Payment method

👉 These features strongly impact churn prediction.

---

# 🖥️ 8. Web Application (Streamlit)

An interactive web app was built using **Streamlit**.

### 🎯 Features:
- Customer input form
- Real-time prediction
- Probability of churn
- Simple UI for non-technical users

---
## 📸 9. Model Predictions

Le modèle prédit deux scénarios possibles :

### 🟢 Client qui ne va PAS churn (Stay)
<p align="center">
  <img src="screenshots/not_churn.png" width="700">
</p>

👉 Le modèle indique que ce client a une faible probabilité de départ.
---


### 🔴 Client qui VA churn (Leave)
<p align="center">
  <img src="screenshots/churn.png" width="700">
</p>

👉 Le modèle détecte un risque élevé de churn, ce qui permet à l’entreprise d’agir (offre, réduction, fidélisation).
## 🚀 10. How to Run the Project

### Step 1: Clone the repository
```bash
git clone https://github.com/your-username/churn-project.git
cd churn-project
```
---
### Step 2: Install dependencies
```bash
pip install -r requirements.txt
```
---
### Step 3: Run Streamlit app
```bash
streamlit run app.py
```
---
## 📦 11. Requirements
- numpy
- pandas
- scikit-learn
- matplotlib
- seaborn
- streamlit
- joblib
---
## 💡 12. Project Skills Demonstrated
- ✔ Machine Learning pipeline (Scikit-learn)
- ✔ Data preprocessing & feature engineering
- ✔ Model evaluation (Accuracy, Recall, F1, ROC-AUC)
- ✔ Hyperparameter tuning (GridSearchCV)
-  ✔ Business insight extraction
- ✔ Deployment using Streamlit
- ✔ End-to-end Data Science project
---
## 👩‍💻 Author

**Full Name:** Chaimaa BENRADOUAN  


## 🌐 Links

- 🔗 GitHub:  https://github.com/chaimaabenradouan
- 💼 LinkedIn: www.linkedin.com/in/chaimaa-benradouan-a10a563a7
- 🌍 Portfolio: https://chaimaabenradouan.github.io/chaimaa-portfolio/  

---

## 📫 Contact

- 📧 Email: chaimaabenradouan20@gmail.com
- 📍 Location: Casablanca, Morocco  