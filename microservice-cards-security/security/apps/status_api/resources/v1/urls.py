from django.urls import path

from security.apps.status_api.resources.v1.views import Statusview

urlpatterns = [
    path('/status', Statusview.as_view())
]