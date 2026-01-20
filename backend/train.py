import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import xgboost as xgb
import lightgbm as lgb

# ----------------------------
# 1. Load cleaned dataset
# ----------------------------
df = pd.read_csv("../data/cleaned_loan_data.csv")

X = df.drop("Default", axis=1)
y = df["Default"]

# ----------------------------
# 2. Load scaler & scale data (for Logistic Regression)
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
# 4. Logistic Regression (scaled data)
# ----------------------------
lr = LogisticRegression(max_iter=3000, solver="lbfgs")
lr.fit(X_train_s, y_train)
joblib.dump(lr, "../data/logistic_model.pkl")

# ----------------------------
# 5. LightGBM (tree-based, no scaling)
# ----------------------------
lgb_model = lgb.LGBMClassifier(
    n_estimators=200,
    learning_rate=0.05,
    random_state=42
)
lgb_model.fit(X_train, y_train)
joblib.dump(lgb_model, "../data/lightgbm_model.pkl")

# ----------------------------
# 6. XGBoost (tree-based, no scaling)
# ----------------------------
xgb_model = xgb.XGBClassifier(
    use_label_encoder=False,
    eval_metric="logloss",
    random_state=42
)
xgb_model.fit(X_train, y_train)
joblib.dump(xgb_model, "../data/xgb_model.pkl")

print("✅ Logistic Regression, LightGBM, and XGBoost trained successfully")
