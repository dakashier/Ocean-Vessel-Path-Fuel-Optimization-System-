import pandas as pd
from sklearn.model_selection import train_test_split     # Task 6 (part 1)
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_absolute_percentage_error
import joblib

df = pd.read_csv(r"C:\Users\Keshauv Prakash\OneDrive\ドキュメント\ocean_vessel_logs.csv")
print(df.head())

all_columns = df.columns.tolist()

y = df['fuel_burn_rate_tons_per_hour']

X = df[[c for c in all_columns if c not in ['vessel_id', 'fuel_burn_rate_tons_per_hour']]]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

model = RandomForestRegressor(n_estimators=60, max_depth=6, random_state=42)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
print(f"Mean Absolute Error: {mae:.4f} tons/hour")

mape = mean_absolute_percentage_error(y_test, y_pred)
print(f"Mean Absolute Percentage Error: {mape*100:.4f}%")

joblib.dump(model, "vessel_fuel_model.pkl")
print("Model saved as vessel_fuel_model.pkl")   
