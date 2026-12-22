# Base ligera (slim): ~8 veces más pequeña que python:3.12
FROM python:3.12-slim

# Adaptador para que la MISMA imagen corra también en AWS Lambda (se ignora en Compose)
COPY --from=public.ecr.aws/awsguru/aws-lambda-adapter:1.1.0 /lambda-adapter /opt/extensions/lambda-adapter
ENV AWS_LWA_PORT=8000 \
    AWS_LWA_READINESS_CHECK_PATH=/salud

WORKDIR /app

# Dependencias primero: lo que cambia poco va arriba (aprovecha la caché de capas)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# El código al final: lo que cambia mucho va abajo
COPY app/ ./app
COPY tests/ ./tests

# Versión visible en /salud (la pasa el pipeline con --build-arg)
ARG VERSION=dev
ENV APP_VERSION=$VERSION

# Usuario sin privilegios (buena práctica)
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/salud')" || exit 1

# 0.0.0.0: si no, el puerto publicado no responde
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
