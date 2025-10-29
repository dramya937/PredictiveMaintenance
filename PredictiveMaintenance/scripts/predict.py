"""Load saved model and run predictions on new sensor data rows."""
import pandas as pd
import joblib
import os
MODEL_IN = os.path.join(os.path.dirname(__file__), '..', 'model.pkl')
DATA_IN = os.path.join(os.path.dirname(__file__), '..', 'data', 'sensors.csv')

def predict_sample(n=10):
    model = joblib.load(MODEL_IN)
    df = pd.read_csv(DATA_IN, parse_dates=['timestamp']).sort_values(['machine_id','timestamp'])
    recent = df.groupby('machine_id').tail(n)
    recent['temp_roll_mean'] = recent.groupby('machine_id')['temperature'].rolling(3, min_periods=1).mean().reset_index(0,drop=True)
    recent['vib_roll_mean'] = recent.groupby('machine_id')['vibration'].rolling(3, min_periods=1).mean().reset_index(0,drop=True)
    features = ['temperature','vibration','pressure','temp_roll_mean','vib_roll_mean','hour']
    recent['hour'] = recent['timestamp'].dt.hour
    X = recent[features]
    preds = model.predict(X)
    recent['pred_time_to_failure'] = preds.astype(int)
    print(recent[['timestamp','machine_id','temperature','vibration','pressure','pred_time_to_failure']])

if __name__ == '__main__':
    predict_sample()
