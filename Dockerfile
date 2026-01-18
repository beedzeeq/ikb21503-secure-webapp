FROM python:3.11-slim

# Security best-practice: create non-root user
RUN useradd -m appuser

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install base deps + optional Postgres driver (works in Docker)
COPY requirements.txt requirements.txt
COPY requirements-postgres.txt requirements-postgres.txt
RUN pip install --no-cache-dir -r requirements.txt -r requirements-postgres.txt

COPY src/ /app/src/

USER appuser

EXPOSE 8000

# Dev/demo command. For production, use a real WSGI server and HTTPS.
CMD ["bash", "-lc", "cd src && python manage.py migrate && python manage.py init_roles && python manage.py runserver 0.0.0.0:8000"]
