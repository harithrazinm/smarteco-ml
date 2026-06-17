import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

df = pd.read_csv("sensor_data.csv")

df["created_at"] = pd.to_datetime(df["created_at"])

df["hour"] = df["created_at"].dt.hour
df["minute"] = df["created_at"].dt.minute

df["next_temp"] = df["temperature"].shift(-1)

df = df.dropna()

X = df[
    [
        "temperature",
        "humidity",
        "hour",
        "minute"
    ]
]

y = df["next_temp"]

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

joblib.dump(
    model,
    "temperature_model.pkl"
)

print("Model Trained")