from enum import Enum


class EmisoresEnum(int, Enum):
    VISA = 1
    MASTERCARD = 2
    AMEX = 3
    CARNET = 4


class EstatusEnum(int, Enum):
    PENDIENTE = 1
    RECHAZADA = 2
    CANCELADA = 3
    APROBADA = 4
