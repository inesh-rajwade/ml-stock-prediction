# Stock Return Prediction with Machine Learning

This project builds a complete machine‑learning pipeline to predict daily returns of the SPY ETF using engineered technical indicators and tree‑based models. It includes:

- Data exploration
- Feature engineering
- Model training and tuning
- Model comparison
- Feature importance analysis
- A full trading strategy backtest

The goal is not to beat the market, but to demonstrate a clean, reproducible ML workflow applied to financial time‑series data.

------------------------------------------------------------

## 1. Data Exploration

Notebook: 01_data_exploration.ipynb

- Loaded SPY historical data
- Visualized price trends
- Examined return distributions
- Checked for missing values and anomalies

------------------------------------------------------------

## 2. Feature Engineering

Notebook: 02_feature_engineering.ipynb

Created a rich feature set including:

- Lagged returns
- Rolling means and volatility
- RSI
- MACD
- Bollinger Bands
- Volume‑based indicators

Saved the processed dataset to:

data/processed/spy_features.csv

------------------------------------------------------------

## 3. Modeling and Backtesting

Notebook: 03_modeling_and_backtesting.ipynb

### Models Trained
- Linear Regression
- Random Forest (manual tuning)
- Random Forest (RandomizedSearchCV tuned)
- Gradient Boosting
- XGBoost (if installed)

### Metrics Evaluated
- MSE
- MAE
- R²

### Feature Importance
Random Forest identified the most predictive features, including lagged returns, volatility measures, and MACD components.

### Final Backtest
A simple long‑only strategy:

signal = 1 if predicted_return > 0 else 0

Compared against Buy & Hold.

Result:
The ML strategy tracked the market but did not outperform Buy & Hold — a realistic outcome for daily return prediction.

------------------------------------------------------------

## Key Learnings

- Daily return prediction is extremely noisy; even strong models struggle to outperform simple benchmarks.
- Tree‑based models capture non‑linear structure better than linear models.
- Feature engineering is often more important than the model itself.
- Backtesting is essential — good metrics do not guarantee a profitable strategy.
- Clean project structure and reproducible notebooks matter for real‑world ML work.

