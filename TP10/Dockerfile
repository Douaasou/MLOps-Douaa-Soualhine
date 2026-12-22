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
RUN useradd --create-home app
USER app
# 5. Le port et la commande
EXPOSE 8000
CMD ["uvicorn", "api.main_securisee:app", "--host", "0.0.0.0", "--port", "8000"]
