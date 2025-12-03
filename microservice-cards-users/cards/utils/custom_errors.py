from rest_framework.exceptions import APIException

class BaseCustomError(APIException):
    def __init__(self, message, code=None, payload=None):
        self.detail = {
            "error": message,
            "code": code,
            "details": payload or {},
        }
        self.status_code = code or 500
        super().__init__(self.detail)

class BadRequestError(BaseCustomError):
    def __init__(self, message="Bad request", payload=None):
        super().__init__(message, code=400, payload=payload)

class InternalServerError(BaseCustomError):
    def __init__(self, message="Internal server error", payload=None):
        super().__init__(message, code=500, payload=payload)

class NoContentError(BaseCustomError):
    def __init__(self, message="No content", payload=None):
        super().__init__(message, code=204, payload=payload)

class DatabaseConnectionError(BaseCustomError):
    def __init__(self, message="Database connection error", payload=None):
        super().__init__(message, code=503, payload=payload)