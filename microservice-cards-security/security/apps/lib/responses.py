from security.utils.custom_errors import BadRequestError, NoContentError, InternalServerError
from rest_framework.response import Response
from rest_framework import status

class EncryptionError(BadRequestError):
    pass
    
class DecryptionError(BadRequestError):
    pass

def GenerateKeysError(message):
    return Response(
        {"detail": message},
        status=status.HTTP_500_INTERNAL_SERVER_ERROR
    )

def GetKeysError(message):
    return Response(
        {"detail": message},
        status=status.HTTP_500_INTERNAL_SERVER_ERROR
    )