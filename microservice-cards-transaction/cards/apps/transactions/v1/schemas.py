from typing import List, Optional

from pydantic import BaseModel, Field, validator
from cards.apps.transactions.v1.enums import EmisoresEnum,EstatusEnum

##########################################################################
########################### REQUESTS #####################################
##########################################################################
class PaymentDataRequest(BaseModel):
    id_emisor: EmisoresEnum = Field(..., alias="idEmisor", strict=True)
    numero_tarjeta: str = Field(..., min_length=16, max_length=16, alias="numeroTarjeta")
    mes_caducidad: str = Field(..., min_length=1, max_length=100, alias="mesCaducidad")
    año_caducidad: str = Field(..., min_length=1, max_length=100, alias="añoCaducidad")
    cvv: str = Field(..., min_length=1, max_length=100, alias="cvv")
    nombre_completo: str = Field(..., min_length=1, max_length=100, alias="nombreCompleto")
    direccion_facturacion:  str = Field(..., min_length=1, max_length=100, alias="direccionFacturacion")
    monto: str = Field(..., min_length=1, max_length=100, alias="monto")

    @validator("id_emisor", pre=True)
    def convertir_id_emisor(cls, value):
        try:
            return EmisoresEnum(value)
        except ValueError:
            raise ValueError(f"idEmisor debe ser un valor entre {list(EmisoresEnum)}")

    class Config:
        validate_assignment = True
        extra = "forbid"

class ReloadDataRequest(BaseModel):
    numero_tarjeta: str = Field(..., min_length=16, max_length=16, alias="numeroTarjeta")
    monto: str = Field(..., min_length=1, max_length=100, alias="monto")
    class Config:
        validate_assignment = True
        extra = "forbid"

class SearchDataRequest(BaseModel):
    fecha_desde: Optional[str] = Field(None, alias="fechaDesde")
    fecha_hasta: Optional[str] = Field(None, alias="fechaHasta")
    monto_minimo: Optional[float] = Field(None, alias="montoMinimo")
    monto_maximo: Optional[float] = Field(None, alias="montoMaximo")
    id_emisor: Optional[EmisoresEnum] = Field(None, alias="idEmisor")
    estatus: Optional[EstatusEnum] = Field(None, alias="estatus")
    destinatario: Optional[str] = Field(None, alias="destinatario")
    correo_electronico: Optional[str] = Field(None, alias="correoElectronico")

    @validator("id_emisor", pre=True)
    def convertir_id_emisor(cls, value):
        if value is None:
            return value
        try:
            return EmisoresEnum(value)
        except ValueError:
            raise ValueError(f"idEmisor debe ser un valor entre {list(EmisoresEnum)}")

    @validator("estatus", pre=True)
    def convertir_estatus(cls, value):
        if value is None:
            return value
        try:
            return EstatusEnum(value)
        except ValueError:
            raise ValueError(f"estatus debe ser un valor entre {list(EstatusEnum)}")

    class Config:
        validate_assignment = True
        extra = "forbid"


##########################################################################
########################### RESPONSES ####################################
##########################################################################

class PaymentResponse(BaseModel):
    id_transaccion: str = Field(..., min_length=1, max_length=100, alias="idTransaccion")
    id_estatus: EstatusEnum = Field(..., alias="idEstatus", strict=True)
    fecha_hora_transaccion: str = Field(..., min_length=1, max_length=100, alias="fechaHoraTransaccion")
    monto: str = Field(..., min_length=1, max_length=100, alias="monto")
    destinatario: str = Field(..., min_length=1, max_length=100, alias="destinatario")
    
    
    @validator("id_estatus", pre=True)
    def convertir_id_estatus(cls, value):
        try:
            return EstatusEnum(value)
        except ValueError:
            raise ValueError(f"idEmisor debe ser un valor entre {list(EstatusEnum)}")

    class Config:
        validate_assignment = True
        extra = "forbid"

class ReloadResponse(BaseModel):
    mensaje: str = Field(..., min_length=1, max_length=100, alias="mensaje")
    id_transaccion: str = Field(..., min_length=1, max_length=100, alias="idTransaccion")

    class Config:
        validate_assignment = True
        extra = "forbid"
