
# 🎓 Student Grades Prediction

![Student Grades Prediction](prediction.png)

## 📌 Project Overview

This project aims to predict students' final mathematics grades using machine learning regression algorithms.

The dataset contains student performance records from two secondary schools in Portugal. Nine regression models were trained and evaluated to identify the best-performing algorithm.

An interactive Streamlit application was developed to predict final grades based on student information.

## 📊 Dataset

- Source: UCI Machine Learning Repository
- Number of students: 395
- Input features: 5
- Target variable: G3 (Final Grade)
- Grade range: 0–20

### Selected Features

| Feature | Description |
|---|---|
| G1 | First-period grade |
| G2 | Second-period grade |
| studytime | Weekly study time |
| failures | Number of past class failures |
| absences | Number of school absences |
| G3 | Final grade (target variable) |

## ⚙️ Project Workflow

1. Data loading
2. Exploratory Data Analysis (EDA)
3. Feature selection
4. Train-test split
5. Regression model training
6. Model performance comparison
7. Model saving
8. Streamlit application development

## 🤖 Machine Learning Models

| Model | R² | RMSE | MAE |
|---|---:|---:|---:|
| Gradient Boosting | 0.8579 | 1.7071 | 1.0618 |
| XGBoost | 0.8537 | 1.7318 | 1.0882 |
| Decision Tree | 0.8412 | 1.8045 | 1.0949 |
| K-Nearest Neighbors | 0.8260 | 1.8887 | 1.2127 |
| Extra Tree | 0.8038 | 2.0055 | 1.2215 |
| ElasticNet | 0.7973 | 2.0387 | 1.2555 |
| Lasso | 0.7966 | 2.0424 | 1.2181 |
| Ridge | 0.7823 | 2.1128 | 1.3392 |
| Linear Regression | 0.7822 | 2.1134 | 1.3394 |

## 🏆 Best Performing Model

**Gradient Boosting Regressor**

- R²: 0.8579
- RMSE: 1.7071
- MAE: 1.0618

Gradient Boosting achieved the highest R² score and the lowest RMSE and MAE values among the evaluated models. Therefore, it was selected for the Streamlit application.

## 💻 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Pickle
- Streamlit
- Google Colab

## 📁 Project Structure

| File | Description |
|---|---|
| 1-StudentGradesPrediction.ipynb | Data analysis and model training |
| app.py | Streamlit web application |
| GradientBoostingRegressor.pkl | Trained prediction model |
| requirements.txt | Required Python libraries |
| prediction.png | Application screenshot |
| README.md | Project documentation |

## 🚀 Installation and Usage

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## 🌐 Streamlit Application

The application provides:

- Interactive student grade prediction
- Model performance comparison
- Grade comparison charts
- Dataset and project information

## 📚 References

- [UCI Student Performance Dataset](https://archive.ics.uci.edu/dataset/320/student+performance)
- [Student Grades Prediction – Aman Kharwal](https://amanxai.com/2021/04/16/student-grades-prediction-with-machine-learning/)

## 👨‍💻 Author

**Önder Coşkun**

Data Scientist

[GitHub Profile](https://github.com/ondercoskun-34)
