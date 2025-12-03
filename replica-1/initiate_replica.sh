#!/bin/bash

echo "⏳ Esperando 5 segundos para que mongoA1 esté disponible..."
sleep 5

echo "🛠️ Intentando iniciar el replicaset 'rsAlt' en mongoA1..."

mongosh --host 'mongoA1' --port 27017 --quiet <<EOF
try {
  rs.status();
  print("ℹ️ El replicaset 'rsAlt' ya está iniciado.");
} catch (err) {
  print("🚀 Iniciando replicaset 'rsAlt'...");
  rs.initiate({
    _id: 'rsAlt',
    members: [
      { _id: 0, host: 'mongoA1:27017', priority: 1 },
      { _id: 1, host: 'mongoA2:27017', priority: 0.5 },
      { _id: 2, host: 'mongoA3:27017', priority: 0.5 }
    ]
  })
}
EOF

echo "⏳ Esperando a que mongoA1 se convierta en PRIMARY..."

# 🔁 Esperar hasta que mongoA1 sea primary
until mongosh --host mongoA1 --port 27017 --quiet --eval 'rs.isMaster().ismaster' | grep -q 'true'
do
  echo "⌛ Aún no es PRIMARY. Esperando 3 segundos más..."
  sleep 3
done

echo "✅ mongoA1 ahora es PRIMARY. Insertando datos..."

mongosh --host 'mongoA1' --port 27017 <<EOF
use PaymentsDB;

print("🔍 Buscando si existe la tarjeta...");
if (db.cards.countDocuments({ numero_tarjeta: "4111111111111111" }) === 0) {
  print("📝 Insertando tarjeta...");
  db.cards.insertOne({
    id_emisor: 1,
    numero_tarjeta: "4111111111111111",
    mes_caducidad: "01",
    anio_caducidad: "2034",
    cvv: "123",
    nombre_completo: "DANIEL PALMA",
    direccion_facturacion: "Av. Reforma 123, CDMX, México",
    fecha_creacion: ISODate("2025-07-24T15:00:00Z"),
    activa: true,
    balance: 113.34,
    email: "danypalma27@gmail.com"
  });
  print("✅ Tarjeta insertada correctamente.");
} else {
  print("ℹ️ Tarjeta ya existe, no se inserta.");
}

print("🔍 Buscando si existe el usuario...");
if (db.users.countDocuments({ correo: "danypalma27@gmail.com" }) === 0) {
  print("📝 Insertando usuario...");
  db.users.insertOne({
    nombre: "Daniel Palma",
    correo: "danypalma27@gmail.com",
    telefono: "5512345678",
    contrasena: "smdklfasdflasmdflasflkas"
  });
  print("✅ Usuario insertado correctamente.");
} else {
  print("ℹ️ Usuario ya existe, no se inserta.");
}
EOF

echo "✅ Script completado con datos insertados correctamente."