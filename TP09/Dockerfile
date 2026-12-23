# 1. Image de depart : Python 3.12, version legere
FROM python:3.12-slim
# 2. Dossier de travail dans l'image
WORKDIR /app
# 3. Les bibliotheques d'abord
COPY requirements.txt .
RUN pip install --default-timeout=300 --no-cache-dir -r requirements.txt
# 4. Puis le code et le modele
COPY api/ ./api/
COPY models/ ./models/
ARG API_VERSION=1.0
ARG MODEL_PATH=models/model.pkl
ENV API_VERSION=${API_VERSION} MODEL_PATH=${MODEL_PATH}
# 5. Le port et la commande
EXPOSE 8000
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
