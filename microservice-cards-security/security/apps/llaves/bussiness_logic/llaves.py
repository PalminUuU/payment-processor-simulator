from rest_framework.response import Response
from rest_framework import status
from security.utils.logger_observer import LoggerObserver
from security.utils.custom_errors import BadRequestError, InternalServerError, NotFoundKeyError

from security.apps.llaves.services.keys_service import KeysService
from security.apps.lib.exceptions import ParameterValidationException, NotFoundKeyException

ERROR_MAPP = {
    ParameterValidationException: BadRequestError,
    NotFoundKeyException: NotFoundKeyError
}

def generate_keys(logger: LoggerObserver):
    logger.add_logger("GenerarLlavesView.get", "Iniciando generacion de llaves", "info")
    try:
        llaves_service = KeysService(logger)
        keys = llaves_service.generate_key_set()
        response = keys.model_dump(by_alias=True, exclude={'expiration'})
        logger.add_logger("GenerarLlavesView.get", "Termino la generacion con exito", "info", response)
        return Response(response, status=status.HTTP_200_OK)
    except Exception as e:
        logger.add_logger("GenerarLlavesView.get", "Ocurrio un error al generar las llaves", "error", str(e))
        raise InternalServerError("Ocurrió un error al generar las llaves")

def get_keys(logger: LoggerObserver, accessId):
    try:
        obtener_llaves_service = KeysService(logger)
        print("obtener_llaves_service", obtener_llaves_service)
        response = obtener_llaves_service.getKeys(accessId)
        print("response", response)
        logger.add_logger("obteniendoLlaves.get", "Termino la generacion con exito", "info", response)
        return Response(response, status=status.HTTP_200_OK)
    except Exception as e:
        logger.add_logger("ObtenerLlaves.get", "no valido", "error", str(e))
        raise InternalServerError("Ocurrió un error al obtener las llaves")