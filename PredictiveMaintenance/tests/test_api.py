import os, json, tempfile, joblib
from app import create_app
import pytest
import pandas as pd

@pytest.fixture
def client(tmp_path, monkeypatch):
    # create a dummy model
    from sklearn.ensemble import RandomForestRegressor
    import numpy as np
    model = RandomForestRegressor(n_estimators=1, random_state=42)
    X = np.zeros((10,6))
    y = np.zeros(10)
    model.fit(X,y)
    model_path = os.path.join(str(tmp_path), 'model.pkl')
    joblib.dump(model, model_path)
    # monkeypatch model location
    monkeypatch.setenv('MODEL_PATH', model_path)
    # create app and override model path loading by copying model to repo root
    joblib.dump(model, 'model.pkl')
    app = create_app()
    app.config['API_KEY'] = 'testkey123'
    return app.test_client()

def test_health(client):
    resp = client.get('/api/health')
    assert resp.status_code == 200
    assert resp.json['status'] == 'ok'

def test_predict_unauthorized(client):
    resp = client.post('/api/predict', json=[{"temperature":0,"vibration":0,"pressure":0,"temp_roll_mean":0,"vib_roll_mean":0,"hour":0}])
    assert resp.status_code == 401

def test_predict_authorized(client):
    headers = {'X-API-KEY':'testkey123'}
    resp = client.post('/api/predict', json=[{"temperature":0,"vibration":0,"pressure":0,"temp_roll_mean":0,"vib_roll_mean":0,"hour":0}], headers=headers)
    assert resp.status_code == 200
    assert 'predictions' in resp.json
