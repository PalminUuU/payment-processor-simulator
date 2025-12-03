
from django.conf import settings
from django.urls import path, include
from cards.apps.transactions.v1 import urls as transacciones_api_urls

base_path = settings.MICROSERVICE_PREFIX

urlpatterns = [
    path(base_path, include(transacciones_api_urls),
    )
]