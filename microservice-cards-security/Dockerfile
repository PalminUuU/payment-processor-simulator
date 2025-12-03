# Usa Python 3.8 como base
FROM python:3.8

# Evita problemas de buffering en logs
ENV PYTHONUNBUFFERED=1

# Define el directorio de trabajo
WORKDIR /app

# Copiar y cachear dependencias primero (para mejorar la velocidad del build)
COPY ./requirements.txt /requirements.txt
RUN pip install --no-cache-dir -r /requirements.txt

# Instalar GnuPG
RUN apt-get update && apt-get install -y gnupg && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Copiar la librería local al contenedor
COPY ./package-crypto /tmp/crypto

# Construir e instalar la librería
RUN python -m pip install --no-cache-dir --upgrade pip setuptools wheel build && \
    python -m build /tmp/crypto && \
    pip install --no-cache-dir /tmp/crypto/dist/*.whl && \
    rm -rf /tmp/crypto


# 🔹 Copiar el código de la aplicación (después de instalar dependencias)
COPY . /app
WORKDIR /app

# Exponer el puerto 8000
EXPOSE 8050

# 🔹 Definir una variable de entorno para evitar errores con Gunicorn
ENV PORT=8050

# Ejecutar Gunicorn con New Relic
CMD newrelic-admin run-program gunicorn --bind 0.0.0.0:$PORT --access-logfile - security.wsgi:application
