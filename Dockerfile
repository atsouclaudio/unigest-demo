FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
# ✅ on crée un utilisateur sans privilèges et on l'utilise
RUN useradd --create-home appuser
USER appuser
CMD ["python", "-m", "app.db"]
