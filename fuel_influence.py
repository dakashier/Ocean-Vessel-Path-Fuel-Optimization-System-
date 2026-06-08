import pandas as pd
import joblib

def predict_fuel_burn(data):
    input_data = pd.DataFrame([data])

    model = joblib.load("vessel_fuel_model.pkl")

    prediction = model.predict(input_data)[0]

    return float(prediction)

if __name__ == "__main__":
    sample = {
        "vessel_deadweight_tons": 38000,
        "wave_height_meters": 2.1,
        "wind_speed_knots": 18.0,
        "ocean_current_speed_knots": 0.5,
        "hull_fouling_index": 1.2
    }
    result = predict_fuel_burn(sample)
    print(f"Predicted fuel burn: {result:.4f} tons/hour")