from django.urls import path
from security.apps.llaves_api.resources.v1.views import GenerarLlavesView, ObtenerLlavesView

path_prefix = "/llaves"

urlpatterns = [
    path(path_prefix, GenerarLlavesView.as_view()),
    path(f"{path_prefix}/<str:accessId>", ObtenerLlavesView.as_view()),
]