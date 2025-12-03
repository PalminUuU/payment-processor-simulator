from datetime import datetime
from cards.utils.custom_errors import BadRequestError, InternalServerError, NoContentError
from cards.database.repositories import CardRepository, TransactionsRepository
from cards.apps.transactions.v1.schemas import PaymentDataRequest,ReloadDataRequest
from bson import ObjectId

class TransactionsServices:
    def __init__(self):
        self.db = TransactionsRepository()
        self.card_repo = CardRepository()

    def process_payment(self, data: PaymentDataRequest) -> dict:
        try:
            filtro = {
                "id_emisor": data.id_emisor.value,
                "numero_tarjeta": data.numero_tarjeta,
                "mes_caducidad": data.mes_caducidad,
                "anio_caducidad": data.año_caducidad,
                "cvv": data.cvv,
                 "nombre_completo": {
                       "$regex": f"^{data.nombre_completo}$",
                       "$options": "i"
                   }
            }

            tarjeta = self.card_repo.find_by_fields(filtro)
            if not tarjeta:
                raise BadRequestError("Los datos de la tarjeta no coinciden con ningún registro.")

            monto_float = float(data.monto)
            if tarjeta.get("balance", 0) < monto_float:
                raise BadRequestError("La tarjeta no cuenta con el saldo suficiente para realizar el pago.")

            now = datetime.utcnow().isoformat()

            transaccion = {
                "id_tarjeta": str(tarjeta["_id"]),
                "id_estatus": 1,
                "fecha_hora_transaccion": now,
                "monto": data.monto,
                "destinatario": "market@tienda.com",
                "descripcion": "Compra en tienda en línea",
                "creada_por": "servicio-pagos",
                "fecha_creacion": now
            }

            result = self.db.insert_transaction(transaccion)
            nuevo_balance = float(tarjeta["balance"]) - monto_float
            self.card_repo.update(tarjeta["_id"], {"balance": nuevo_balance})
            return {
                "idTransaccion": str(result.inserted_id),
                "idEstatus": 1,
                "fechaHoraTransaccion": now,
                "monto": data.monto,
                "destinatario": "market@tienda.com"
            }

        except BadRequestError:
            raise
        except Exception as e:
            raise InternalServerError(f"Error al procesar la transacción: {str(e)}")
        
    def process_reload(self, data: ReloadDataRequest) -> dict:
        try:
            tarjeta = self.card_repo.find_one({"numero_tarjeta": data.numero_tarjeta})
            if not tarjeta:
                raise BadRequestError("No se encontró la tarjeta con ese número.")
    
            monto_float = float(data.monto)
            nuevo_balance = float(tarjeta["balance"]) + monto_float
    
            # Actualizar balance
            self.card_repo.update(tarjeta["_id"], {"balance": nuevo_balance})
    
            now = datetime.utcnow().isoformat()
    
            # Registrar transacción de recarga
            transaccion = {
                "id_tarjeta": str(tarjeta["_id"]),
                "id_estatus": 1,  # 1 = aprobado
                "fecha_hora_transaccion": now,
                "monto": data.monto,
                "destinatario": "market@tienda.com",
                "descripcion": "Recarga de saldo",
                "creada_por": "servicio-recargas",
                "fecha_creacion": now
            }
    
            result = self.db.insert_transaction(transaccion)
    
            return {
                "mensaje": "Recarga exitosa",
                "idTransaccion": str(result.inserted_id)
            }
    
        except BadRequestError:
            raise
        except Exception as e:
            raise InternalServerError(f"Error al procesar la recarga: {str(e)}")

    def validate_transaction(self, transaccion_id: str) -> dict:
        try:
            if not ObjectId.is_valid(transaccion_id):
                raise BadRequestError("ID de transacción inválido.")    
            transaccion = self.db.get_by_id(ObjectId(transaccion_id))
            if not transaccion:
                raise BadRequestError("Transacción no encontrada.")    
            if transaccion.get("id_estatus") != 1:
                raise BadRequestError("Solo pueden aprobarse transacciones con estatus 1.")    
            self.db.update(ObjectId(transaccion_id), {"id_estatus": 4})    
            return {
                "mensaje": "Transacción validada exitosamente",
                "idTransaccion": transaccion_id
            }    
        except BadRequestError:
            raise
        except Exception as e:
            raise InternalServerError(f"No se pudo validar la transacción: {str(e)}")       