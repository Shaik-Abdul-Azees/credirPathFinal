import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# ----------------------------
# 1. Load cleaned dataset
# ----------------------------
df = pd.read_csv("../data/cleaned_loan_data.csv")

X = df.drop("Default", axis=1)
y = df["Default"]

# ----------------------------
# 2. Load scaler (for Logistic Regression)
# ----------------------------
scaler = joblib.load("../data/scaler.pkl")
X_scaled = scaler.transform(X)

# ----------------------------
# 3. Train-test split
# ----------------------------
X_train_s, X_test_s, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

X_train, X_test, _, _ = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ----------------------------
# 4. Load models
# ----------------------------
lr = joblib.load("../data/logistic_model.pkl")
lgb_model = joblib.load("../data/lightgbm_model.pkl")
xgb_model = joblib.load("../data/xgb_model.pkl")

# ----------------------------
# 5. Predictions
# ----------------------------
lr_pred = lr.predict(X_test_s)
lgb_pred = lgb_model.predict(X_test)
xgb_pred = xgb_model.predict(X_test)

# ----------------------------
# 6. Accuracy scores (×100)
# ----------------------------
accuracies = {
    "Logistic Regression": accuracy_score(y_test, lr_pred) * 100,
    "LightGBM": accuracy_score(y_test, lgb_pred) * 100,
    "XGBoost": accuracy_score(y_test, xgb_pred) * 100
}

print("\n📊 MODEL ACCURACY RESULTS (%)")
for model, acc in accuracies.items():
    print(f"{model:20s}: {acc:.2f}%")

# ----------------------------
# 7. Best model
# ----------------------------
best_model = max(accuracies, key=accuracies.get)

print("\n🏆 BEST MODEL")
print(f"Model Name : {best_model}")
print(f"Accuracy   : {accuracies[best_model]:.2f}%")

# ----------------------------
# 8. Classification report (best model)
# ----------------------------
print("\n📄 CLASSIFICATION REPORT (Best Model)")

if best_model == "Logistic Regression":
    print(classification_report(y_test, lr_pred))
elif best_model == "LightGBM":
    print(classification_report(y_test, lgb_pred))
else:
    print(classification_report(y_test, xgb_pred))
