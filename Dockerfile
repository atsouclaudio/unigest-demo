FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
# ❌ FAILLE : aucune instruction USER, le conteneur tourne en root
CMD ["python", "-m", "app.db"]
