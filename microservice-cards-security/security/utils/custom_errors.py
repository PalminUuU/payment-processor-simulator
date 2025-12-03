from rest_framework.exceptions import APIException
from rest_framework import status

class BaseCustomError(APIException):
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    default_detail = "An unexpected error occurred"
    default_code = "internal_error"

    def __init__(self, message=None, code=None, payload=None):
        if message is not None:
            self.detail = {
                "error": message,
                "code": code or self.status_code,
                "details": payload or {}
            }
        super().__init__(self.detail)

class BadRequestError(BaseCustomError):
    status_code = status.HTTP_400_BAD_REQUEST
    default_code = "bad_request"

class InternalServerError(BaseCustomError):
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
    default_code = "internal_error"

class NotFoundKeyError(BaseCustomError):
    status_code = status.HTTP_404_NOT_FOUND
    default_code = "not_found"

class NoContentError(BaseCustomError):
    status_code = status.HTTP_204_NO_CONTENT
    default_detail = "No content"
    default_code = "no_content"

class DatabaseConnectionError(BaseCustomError):
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    default_detail = "Database connection error"
    default_code = "db_error"