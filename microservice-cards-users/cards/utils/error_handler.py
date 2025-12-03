from rest_framework.response import Response
from rest_framework import status
from logging import getLogger
from pydantic import ValidationError

logger = getLogger(f"lib.{__name__}")

def handle_validation_error(error: ValidationError) -> str:
    formatted_errors = "Los siguientes campos no cumplen con el formato esperado: "
    total_errors = len(error.errors())
    for idx, err in enumerate(error.errors()):
        separator = "" if idx == total_errors - 1 else ", "
        formatted_errors += f"{err.get('loc', [''])[-1]}{separator}"
    return formatted_errors


def handle_error(exception, _logger=None):
    logger.error(exception, exc_info=True)

    if isinstance(exception, ValidationError):
        error_message = handle_validation_error(exception)
        return Response(
            {"mensaje": "Error en la solicitud", "detalles": error_message},
            status=status.HTTP_400_BAD_REQUEST
        )

    raise exception