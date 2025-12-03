from cards.utils.logger_observer import LoggerObserver
from crypto.decorators import security_process
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from cards.apps.transactions.v1.services.transactions_services import TransactionsServices
from cards.apps.transactions.v1.schemas import  (
PaymentDataRequest, 
ReloadDataRequest, 
PaymentResponse,
ReloadResponse
)
from cards.utils.error_handler import handle_error
from crypto.decorators import security_process
from cards.utils.specs import (
payment_decrypt_spec, 
payment_encrypt_spec,
reload_decrypt_spec,
reload_encrypt_spec
)

class Statusview(APIView):
    def get(self, request):
        res = {"mensaje": "OK"}
        return Response(res)

class PaymentsView(APIView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.transactions_services = TransactionsServices()
        
    @security_process(decrypt=payment_decrypt_spec , encrypt=payment_encrypt_spec)
    def post(self, request, *args, **kwargs):
        logger = LoggerObserver(request)
        logger.add_logger("PaymentsView.post", "init", "info")

        try:
            data_validated = PaymentDataRequest(**request.data)
            logger.add_logger("PaymentsView.post", "validated", "info", data_validated.dict())

            result = self.transactions_services.process_payment(data_validated)
            logger.add_logger("PaymentsView.post", "processed", "info", result)

            response = PaymentResponse(**result)
            return Response(response.dict(by_alias=True), status=status.HTTP_201_CREATED)

        except Exception as e:
            logger.add_logger("PaymentsView.post", "error", "error", str(e))
            return handle_error(e, logger)

class ReloadsView(APIView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.transactions_services = TransactionsServices()

    @security_process(decrypt=reload_decrypt_spec , encrypt=reload_encrypt_spec)
    def put(self, request, *args, **kwargs):
        logger = LoggerObserver(request)
        logger.add_logger("AddFundsView.post", "init", "info")
        try:
            data_validated = ReloadDataRequest(**request.data)
            logger.add_logger("ReloadsView.post", "validated", "info", data_validated.dict())

            result = self.transactions_services.process_reload(data_validated)
            logger.add_logger("PaymentsView.post", "processed", "info", result)

            response = ReloadResponse(**result)
            return Response(response.dict(by_alias=True), status=status.HTTP_200_OK)

        except Exception as e:
            logger.add_logger("ReloadsView.post", "error", "error", str(e))
            return handle_error(e, logger)

class ValidateTransactions(APIView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.transactions_services = TransactionsServices()

    @security_process(encrypt=reload_encrypt_spec)    
    def get(self, request, transaccion_id, *args, **kwargs):
        logger = LoggerObserver(request)
        logger.add_logger("ValidateTransactions.get", "init", "info")
        try:
            result = self.transactions_services.validate_transaction(transaccion_id)
            logger.add_logger("ValidateTransactions.get", "validated", "info", result)

            return Response(result, status=status.HTTP_200_OK)

        except Exception as e:
            logger.add_logger("ValidateTransactions.get", "error", "error", str(e))
            return handle_error(e, logger)
