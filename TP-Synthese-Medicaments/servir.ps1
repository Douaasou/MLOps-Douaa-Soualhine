$env:MLFLOW_TRACKING_URI = 'http://127.0.0.1:5000'
python -m mlflow models serve -m 'models:/medicament-generique@production' --host 127.0.0.1 --port 8000 --env-manager local
