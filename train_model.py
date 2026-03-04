import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import joblib

df = pd.read_csv("railway_data.csv")

le = LabelEncoder()
df["Route"] = le.fit_transform(df["Route"])

X = df[["Route", "Hour", "Weekend", "Holiday", "Coaches"]]
y = df["Passenger_Count"]

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump((model, le), "demand_model.pkl")

print("Model Trained and Saved!")