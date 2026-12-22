
# 🎓 Student Grades Prediction

A machine learning regression project designed to predict students' final mathematics grades using academic performance and study-related features.

![Student Grades Prediction](prediction.png)

## Project Overview

This project compares nine regression algorithms to identify the best-performing model for student grade prediction. The selected model is integrated into an interactive Streamlit application.

## Dataset

- **Source:** UCI Machine Learning Repository
- **Samples:** 395 students
- **Input features:** 5
- **Target variable:** G3 (Final Grade)
- **Grade range:** 0–20
- **Train-test split:** 80% / 20%

| Feature | Description |
|---|---|
| G1 | First-period grade |
| G2 | Second-period grade |
| studytime | Weekly study time |
| failures | Previous class failures |
| absences | School absences |

## Methodology

- Exploratory Data Analysis (EDA)
- Feature selection
- Regression model training
- Model evaluation and comparison
- Model serialization using Pickle
- Interactive application development

## Model Performance

| Model | R² | RMSE | MAE |
|---|---:|---:|---:|
| **Gradient Boosting** | **0.8579** | **1.7071** | **1.0618** |
| XGBoost | 0.8537 | 1.7318 | 1.0882 |
| Decision Tree | 0.8412 | 1.8045 | 1.0949 |
| K-Nearest Neighbors | 0.8260 | 1.8887 | 1.2127 |
| Extra Tree | 0.8038 | 2.0055 | 1.2215 |
| ElasticNet | 0.7973 | 2.0387 | 1.2555 |
| Lasso | 0.7966 | 2.0424 | 1.2181 |
| Ridge | 0.7823 | 2.1128 | 1.3392 |
| Linear Regression | 0.7822 | 2.1134 | 1.3394 |

**Best Model:** Gradient Boosting Regressor

The selected model explains approximately 85.79% of the variance in final grades, with a mean absolute error of 1.06 grade points on the test set.

## Tech Stack

- Python
- Pandas & NumPy
- Matplotlib & Seaborn
- Scikit-learn & XGBoost
- Pickle
- Streamlit
- Google Colab

## Project Structure

| File | Description |
|---|---|
| 1-StudentGradesPrediction.ipynb | Data analysis and model training |
| app.py | Streamlit application |
| GradientBoostingRegressor.pkl | Trained prediction model |
| requirements.txt | Project dependencies |
| prediction.png | Application preview |
| README.md | Project documentation |

## Installation and Usage

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
streamlit run app.py
```

## Application Features

- Interactive final grade prediction
- Regression model comparison
- Academic performance visualization
- Dataset and feature information

## Limitations

The model relies on historical data from two Portuguese schools. Previous grades are strong predictors, and performance on students from other schools has not been validated.

## References

- [UCI Student Performance Dataset](https://archive.ics.uci.edu/dataset/320/student+performance)
- [Original Project Reference](https://amanxai.com/2021/04/16/student-grades-prediction-with-machine-learning/)

## Author

**Önder Coşkun** | Data Scientist

[GitHub Profile](https://github.com/ondercoskun-34)
