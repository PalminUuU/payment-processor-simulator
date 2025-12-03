# 💳 Full Stack Payment System – Demo Técnica

Este proyecto es un sistema de pagos full stack que integra una réplica de MongoDB, microservicios en Docker y una aplicación React para simular el flujo completo de pago con tarjeta.

---

## ⚙️ Requisitos previos

* Docker y Docker Compose instalados
* Node.js y npm instalados
* Acceso a puertos locales: `27017`, `8000`, `8050`, etc.

---

## ⚡️ Instalación y ejecución

### 1. Dar permisos de ejecución

Antes de iniciar, asegúrate de otorgar permisos a los scripts:

```bash
chmod +x start_all.sh
chmod +x replica-1/initiate_replica.sh
```

### 2. Iniciar el sistema completo

Ejecuta el script principal desde la raíz del proyecto:

```bash
./start_all.sh
```

Este script se encargará de:

* Levantar la réplica MongoDB (`replica-1`) y cargar datos de prueba.
* Iniciar los microservicios en Docker.
* Levantar la aplicación React (`react-login-payment-app`).

---

## 🔐 Credenciales de prueba

Puedes iniciar sesión usando los siguientes datos de ejemplo:

```txt
Correo electrónico: danypalma27@gmail.com
Contraseña: smdklfasdflasmdflasflkas
```

---

## 💳 Datos de tarjeta de prueba

Al iniciar sesión, podrás realizar una transacción usando los siguientes datos:

```json
{
  "emisor": "visa",
  "numero_tarjeta": "4111111111111111",
  "mes_caducidad": "01",
  "anio_caducidad": "2034",
  "cvv": "123",
  "nombre_completo": "DANIEL PALMA",
  "direccion_facturacion": "Av. Reforma 123, CDMX, México",
  "monto": 100.00
}
```

📌 **Importante:** Para que la transacción sea exitosa, el monto debe ser menor o igual a `113.34`, que es el saldo inicial de la tarjeta cargada en la base de datos.

---

## 💻 Flujo esperado

1. Ingresa con el usuario de prueba.
2. Ingresa los datos de la tarjeta.
3. Realiza una transacción con un monto válido.
4. Verifica el resultado en pantalla o revisa la base de datos usando [MongoDB Compass](https://www.mongodb.com/products/compass) con esta URI:

```txt
mongodb://localhost:27017/?directConnection=true
```

---

## 📦 Estructura del proyecto

```
.
├── install_all.sh              # Script principal para levantar todo
├── replica-1/                  # Entorno de réplica MongoDB con inserción de datos
│   └── initiate_replica.sh
├── microservice-cards-*/       # Microservicios backend en Docker
├── react-login-payment-app/    # Frontend en React
```

---

## 🥭 Notas

* El entorno está pensado para pruebas locales.
* El usuario y la tarjeta son de prueba. Puedes modificar los datos en `initiate_replica.sh`.
* Cada microservicio contiene su propia documetnacion en formato YAML Swagger 3.0 en la raiz del proyecto

---

## 🙌 Autor

Daniel Palma – Full Stack Engineer
