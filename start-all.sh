#!/bin/bash

echo "📦 Iniciando entorno completo..."

# Paso 1 - Levantar la réplica Mongo con inserciones
echo "🔐 Levantando entorno Mongo (replica-1)..."
(cd replica-1 && docker-compose up -d --build)

echo "⏳ Esperando a que Mongo esté configurado e insertando datos..."
sleep 20

# Paso 2 - Microservicios (en orden deseado)
echo "🚀 Levantando microservicio: microservice-cards-transaction"
(cd microservice-cards-transaction && docker-compose up -d --build)

echo "🚀 Levantando microservicio: microservice-cards-security"
(cd microservice-cards-security && docker-compose up -d --build)

echo "🚀 Levantando microservicio: microservice-cards-users"
(cd microservice-cards-users && docker-compose up -d --build)

# Paso 3 - React App
echo "⚛️ Iniciando aplicación React..."
(cd react-login-payment-app && npm install && npm start)