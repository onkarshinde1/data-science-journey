import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

# Data: diabetes dataset, 10 features, target = disease progression
X, y = load_diabetes(return_X_y=True)

# Train/test split (80/20). Scaler (if used) must be fit on train only,
# otherwise test info leaks into training.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("MAE :", round(mean_absolute_error(y_test, pred), 2))
print("RMSE:", round(mean_squared_error(y_test, pred) ** 0.5, 2))
print("R2  :", round(r2_score(y_test, pred), 3))
print("Intercept:", round(model.intercept_, 2))
print("Top 3 features:", np.argsort(np.abs(model.coef_))[-3:])
