Predictive Maintenance with Azure Machine Learning
-------------------------------------------------
This repository contains a sample project scaffold for building a predictive maintenance solution using Azure ML.

Structure:
- data/: sample sensor and log CSVs
- notebooks/: example notebooks for preprocessing, training, and evaluation
- scripts/: production scripts for training, prediction, and log analysis (Azure ML-enabled examples)
- dashboard/: placeholder for Power BI pbix (not included)
- app/: Flask API to serve real-time predictions
- requirements.txt: python dependencies

How to use:
1. Create a Python environment (see requirements.txt).
2. Inspect data/sensors.csv and data/logs.csv.
3. Run scripts/train.py to train a local model or adapt it to Azure ML SDK.
4. Run scripts/predict.py to produce predictions from a saved model.
5. Use app/api.py to serve predictions (Flask).
6. Import dashboard/powerbi_dashboard_placeholder.txt into Power BI Desktop and connect to the model output or data files.

Notes:
- The included scripts contain comments showing where to integrate Azure ML (workspace, experiment, run).
- The Power BI dashboard (.pbix) cannot be generated programmatically here; place your .pbix in dashboard/ if you have one.


Enhancements added:
- Real Jupyter notebooks in notebooks/*.ipynb
- aml_config.json and azure-pipelines.yml for Azure CI/CD examples
- Power BI dashboard guideline at dashboard/powerbi_guideline.md
- Flask API extended with API-key auth and a minimal OpenAPI endpoint for Swagger
- tests/ with pytest tests and GitHub Actions workflow at .github/workflows/ci.yml

Run locally:
1) pip install -r requirements.txt
2) python scripts/train.py
3) flask app: python run.py  # app listens on port 5000, default API_KEY is 'testkey123' for local testing
