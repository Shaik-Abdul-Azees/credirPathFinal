import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
import os
import joblib

def preprocess_data(input_path, output_dir="../data"):
    """
    input_path : path to original CSV file
    output_dir : directory where cleaned data & objects will be saved
    """

    # 1. Load original dataset
    df = pd.read_csv(input_path)

    # 2. Drop LoanID (not useful for prediction)
    if "LoanID" in df.columns:
        df.drop(columns=["LoanID"], inplace=True)

    # 3. Encode categorical columns
    cat_cols = df.select_dtypes(include="object").columns
    encoders = {}

    for col in cat_cols:
        le = LabelEncoder()
        # fill missing categorical values before encoding
        df[col] = df[col].fillna("MISSING")
        df[col] = le.fit_transform(df[col])
        encoders[col] = le

    # 4. Ensure output directory exists
    # resolve output_dir relative to this script if a relative path was provided
    if not os.path.isabs(output_dir):
        output_dir = os.path.normpath(os.path.join(os.path.dirname(__file__), output_dir))
    os.makedirs(output_dir, exist_ok=True)

    # 5. Save cleaned (encoded, NOT scaled) dataset
    cleaned_path = os.path.join(output_dir, "cleaned_loan_data.csv")
    df.to_csv(cleaned_path, index=False)

    # 6. Split features and target
    if "Default" not in df.columns:
        raise KeyError("Expected target column 'Default' not found in input data")
    X = df.drop("Default", axis=1)
    y = df["Default"]

    # 7. Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # 8. Save scaler & encoders (VERY IMPORTANT for API)
    joblib.dump(scaler, os.path.join(output_dir, "scaler.pkl"))
    joblib.dump(encoders, os.path.join(output_dir, "encoders.pkl"))

    print("✅ Preprocessing completed successfully")
    print(f"📁 Cleaned dataset saved at: {cleaned_path}")

    return X_scaled, y


if __name__ == "__main__":
    base_dir = os.path.dirname(__file__)
    input_path = os.path.normpath(os.path.join(base_dir, "..", "data", "Loan_default.csv"))
    try:
        preprocess_data(input_path)
    except Exception as e:
        print("❌ Error during preprocessing:", e)
        raise
