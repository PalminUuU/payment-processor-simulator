# Usa una imagen oficial de Python 3.8 como base
FROM python:3.8

# Configura variables de entorno
ENV PYTHONUNBUFFERED 1
# Copiar y cachear dependencias primero (para mejorar la velocidad del build)
COPY ./requirements.txt /requirements.txt
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir -r /requirements.txt

# Copiar la librería local al contenedor
COPY ./package-crypto /tmp/crypto

# Construir e instalar la librería
RUN python -m pip install --no-cache-dir --upgrade pip setuptools wheel build && \
    python -m build /tmp/crypto && \
    pip install --no-cache-dir /tmp/crypto/dist/*.whl && \
    rm -rf /tmp/crypto

# Agregar el código de la aplicación
COPY . /code
WORKDIR /code

# Exponer el puerto del servidor
EXPOSE 8000

# Ejecutar Gunicorn con New Relic en local
CMD newrelic-admin run-program gunicorn --bind 0.0.0.0:8000 --access-logfile - cards.wsgi:application