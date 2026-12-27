
# 💎 Diamond Price Prediction

An end-to-end Machine Learning project that predicts diamond prices based on their physical characteristics and quality attributes using a hyperparameter-tuned XGBoost model.

## 🚀 Live Application

[Launch Diamond Price Prediction App](https://diamond-price-prediction-amulya.streamlit.app/)

## 📌 Project Objective

The objective of this project is to develop a machine learning model that estimates diamond prices based on attributes such as carat weight, cut, color, clarity, depth, table and physical dimensions.

## 📊 Dataset Overview

- Original dataset: 53,940 records
- Cleaned dataset: 53,775 records
- Input features: 9
- Target variable: Price
- Training data: 80%
- Testing data: 20%

### Input Features

| Feature | Description |
|---|---|
| carat | Weight of the diamond |
| cut | Quality of the diamond cut |
| color | Diamond color grade |
| clarity | Diamond clarity grade |
| depth | Total depth percentage |
| table | Width of the top surface relative to diamond width |
| x | Length in millimeters |
| y | Width in millimeters |
| z | Height in millimeters |

## 🔄 Project Workflow

1. Data understanding
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Outlier analysis
5. Correlation analysis
6. Feature encoding and scaling where required
7. Train-test split
8. Model training and evaluation
9. Cross-validation
10. Hyperparameter tuning
11. Final model selection
12. Prediction demonstration
13. Model saving and verification
14. Streamlit application development
15. Cloud deployment

## 🤖 Machine Learning Models

The following regression models were implemented and evaluated:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor
- AdaBoost Regressor
- Support Vector Regression (SVR)
- XGBoost Regressor

Random Forest and XGBoost were further optimized using RandomizedSearchCV.

The tuned XGBoost model was selected based on cross-validation RMSE.

## 📈 Final Model Performance

**Final Model: Tuned XGBoost Regressor**

| Evaluation Metric | Test Result |
|---|---:|
| Mean Absolute Error (MAE) | 282.90 |
| Mean Squared Error (MSE) | 289,603.44 |
| Root Mean Squared Error (RMSE) | 538.15 |
| R² Score | 0.9817 |

The model explained approximately 98.17% of the price variance in the test dataset.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- Streamlit
- Google Colab
- GitHub
- Streamlit Community Cloud

## ✨ Application Features

- Interactive and user-friendly interface
- Numerical and categorical input fields
- Automatic data preprocessing
- Instant diamond price estimation
- Integration with a trained XGBoost pipeline
- Cloud-based accessibility

## 📂 Repository Structure

```text
Diamond-Price-Prediction/
│
├── app.py
├── diamond_price_model.pkl
├── requirements.txt
└── README.md
```

## 💻 Run Locally

Clone the repository:

```bash
git clone https://github.com/AmulyaMadapathi/Diamond-Price-Prediction.git
```

Navigate to the project directory:

```bash
cd Diamond-Price-Prediction
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## ☁️ Deployment

The trained machine learning pipeline was saved using Joblib and integrated into a Streamlit application.

The application was deployed using GitHub and Streamlit Community Cloud. Prediction functionality was successfully tested after deployment.

## ⚠️ Limitations

- Predictions depend on the pricing patterns of the training dataset.
- Current market conditions and additional commercial pricing factors are not included.
- The test dataset was also used during initial model comparison.
- Reliable independent external validation is required before commercial use.
- Predictions for diamonds outside the training data distribution should be interpreted cautiously.

## 🔮 Future Enhancements

- Validate the model using reliable external datasets.
- Incorporate current diamond market prices.
- Support batch predictions through CSV uploads.
- Add prediction uncertainty estimates.
- Improve input validation and application visualizations.

## 📝 Conclusion

This project demonstrates a complete machine learning workflow, from data cleaning and exploratory data analysis to model optimization and cloud deployment.

The tuned XGBoost model achieved strong predictive performance on the original test dataset and was successfully integrated into an interactive Streamlit application.

## 👩‍💻 Author

**Madapathi Amulya**

B.Tech – Computer Science and Engineering (AI & ML)

[GitHub Profile](https://github.com/AmulyaMadapathi)

