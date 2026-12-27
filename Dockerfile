FROM python:3.12-slim-trixie
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app

# Шаг 3. Установи pg_dump и age здесь

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py backup.py ./
USER 10001
EXPOSE 8080
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app"]
