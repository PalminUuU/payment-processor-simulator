from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings

from security.utils.logger_observer import LoggerObserver
from security.apps.llaves.bussiness_logic.llaves import generate_keys, get_keys


class GenerarLlavesView(APIView):
    def get(self, request):
        logger = LoggerObserver(request)
        logger.add_logger("GenerarLlavesView.get", "init", "info")
        return generate_keys(logger=logger)

class ObtenerLlavesView(APIView):
    def get(self, request, accessId: str):
        logger = LoggerObserver(request)
        logger.add_logger("ObtenerLlavesView.get", "init", "info")

        return get_keys(
            logger=logger,
            accessId=accessId
        )

