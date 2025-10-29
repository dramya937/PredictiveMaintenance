"""Train a simple regression model to predict time_to_failure.
This script is written to run locally but includes comments showing how to adapt to Azure ML.
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
import joblib
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'sensors.csv')
MODEL_OUT = os.path.join(os.path.dirname(__file__), '..', 'model.pkl')

def load_data(path=DATA_PATH):
    df = pd.read_csv(path, parse_dates=['timestamp'])
    # Basic features: rolling aggregations by machine
    df = df.sort_values(['machine_id','timestamp'])
    df['temp_roll_mean'] = df.groupby('machine_id')['temperature'].rolling(3, min_periods=1).mean().reset_index(0,drop=True)
    df['vib_roll_mean'] = df.groupby('machine_id')['vibration'].rolling(3, min_periods=1).mean().reset_index(0,drop=True)
    df['hour'] = df['timestamp'].dt.hour
    return df.dropna()

def train():
    df = load_data()
    features = ['temperature','vibration','pressure','temp_roll_mean','vib_roll_mean','hour']
    X = df[features]
    y = df['time_to_failure']
    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

    model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print('MAE:', mean_absolute_error(y_test, preds))
    print('RMSE:', mean_squared_error(y_test, preds, squared=False))

    joblib.dump(model, MODEL_OUT)
    print('Saved model to', MODEL_OUT)

if __name__ == '__main__':
    train()

# Azure ML integration hint:
# - To run this in Azure ML, create a ScriptRunConfig pointing to this script,
#   define conda_dependencies, and submit an Experiment. Use Model.register to save the model.
