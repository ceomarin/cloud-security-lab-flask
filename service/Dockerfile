# Dockerfile para el servicio

# Etapa base
FROM python:3.11-slim AS base

WORKDIR /app

# Copiar archivos de requerimientos
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir gunicorn

# Etapa de producción
FROM base AS production
COPY source/ ./source/
EXPOSE 8000
CMD ["python3", "source/service.py"]
#CMD ["gunicorn", "-b", "0.0.0.0:8000", "source/service:app"]
#CMD ["python", "-c", "print('Container started!')"]

# Etapa de pruebas
FROM base AS test
COPY tests/ ./tests/
COPY source/ ./source/
# Instalación de pytest y pytest-cov
RUN pip install --no-cache-dir pytest pytest-cov

# Comando para ejecutar las pruebas y generar el informe de cobertura
CMD ["pytest", "--cov=source", "--cov-report=html:reports/", "--junitxml=reports/results.xml", "./tests"]