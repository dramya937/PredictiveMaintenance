from flask import Blueprint, request, jsonify, current_app, abort
import joblib, os, pandas as pd, functools
bp = Blueprint('api', __name__, url_prefix='/api')
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'model.pkl')

# Simple API key auth decorator
def require_api_key(f):
    @functools.wraps(f)
    def decorated(*args, **kwargs):
        key = request.headers.get('X-API-KEY') or request.args.get('api_key')
        configured = current_app.config.get('API_KEY') or os.environ.get('API_KEY')
        if not configured or not key or key != configured:
            return jsonify({'error':'unauthorized'}), 401
        return f(*args, **kwargs)
    return decorated

@bp.route('/health', methods=['GET'])
def health():
    return jsonify({'status':'ok'})

@bp.route('/predict', methods=['POST'])
@require_api_key
def predict():
    data = request.get_json()
    if not data:
        return jsonify({'error':'no data provided'}), 400
    model = joblib.load(MODEL_PATH)
    df = pd.DataFrame(data)
    preds = model.predict(df)
    return jsonify({'predictions': preds.tolist()})

# Simple endpoint returning OpenAPI-style JSON for Swagger UI (minimal)
@bp.route('/openapi.json', methods=['GET'])
def openapi():
    spec = {
        "openapi": "3.0.0",
        "info": {"title":"PredictiveMaintenance API","version":"1.0"},
        "paths": {
            "/api/predict": {
                "post": {
                    "summary":"Predict time_to_failure for records",
                    "parameters": [{"name":"X-API-KEY","in":"header","required":True,"schema":{"type":"string"}}],
                    "requestBody": {"content":{"application/json":{"schema":{"type":"array","items":{"type":"object"}}}}},
                    "responses": {"200":{"description":"Predictions"}}
                }
            }
        }
    }
    return jsonify(spec)
