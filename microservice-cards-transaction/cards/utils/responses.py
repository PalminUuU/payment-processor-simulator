from cards.utils.custom_errors import(
    NoContentError,
    BadRequestError,
)

    
class RequestSerializerError(BadRequestError):
    pass
    
class ExpiredCodeError(BadRequestError):
    pass

class VerificationCodeError(BadRequestError):
    pass   

class AppChannelError(BadRequestError):
    pass   

class NoMatch(NoContentError):
    pass   


