import pandas as pd
import numpy as np
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

# Path configuration
DATA_PATH = os.path.join('..', 'data', 'aqi_data.csv')
MODEL_SAVE_PATH = 'green_aqi_model.pkl'

def train():

    if not os.path.exists(DATA_PATH):
        print(f"Error: Data file not found at {DATA_PATH}")
        return

    print(f"Loading data from: {DATA_PATH}")
    df = pd.read_csv(DATA_PATH)

    df.columns = df.columns.str.strip()

    features = ['PM2.5', 'PM10', 'NO2', 'NH3', 'SO2', 'CO', 'OZONE']
    target = 'AQI'

    df_clean = df.dropna(subset=features + [target])

    X = df_clean[features]
    y = df_clean[target]

    print(f"Training on {len(X)} records...")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('model', RandomForestRegressor(
            n_estimators=50,
            max_depth=10,
            random_state=42
        ))
    ])

    # Train
    pipeline.fit(X_train, y_train)

    # ===============================
    # MODEL EVALUATION
    # ===============================
    y_pred = pipeline.predict(X_test)

    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)

    print("\n========== MODEL PERFORMANCE ==========")
    print(f"R2 Score  : {r2:.4f}")
    print(f"MAE       : {mae:.4f}")
    print(f"RMSE      : {rmse:.4f}")
    print("=======================================\n")

    # Save model
    joblib.dump(pipeline, MODEL_SAVE_PATH)
    print(f"Model saved as {MODEL_SAVE_PATH}")

    # Save sample
    sample_path = os.path.join('..', 'data', 'processed_sample.csv')
    df_clean.tail(50).to_csv(sample_path, index=False)
    print(f"Simulation sample saved at {sample_path}")


if __name__ == "__main__":
    train()