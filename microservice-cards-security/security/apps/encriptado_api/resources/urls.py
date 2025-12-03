from django.urls import path, include
from security.apps.encriptado_api.resources.v1 import urls as v1_urls
from django.conf import settings
version = str(settings.MICROSERVICE_VERSION)

urlpatterns = [
    path(version, include(v1_urls))
]