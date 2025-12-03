from django.urls import path, include
from django.conf import settings
from cards.apps.transactions.v1.views import PaymentsView,Statusview,ReloadsView,ValidateTransactions

MICROSERVICE_VERSION = "v1/"


v1 = [
    path("status", Statusview.as_view(), name="status"),
    path("payments", PaymentsView.as_view(), name="payment"),
    path("reloads", ReloadsView.as_view(), name="reloads"), 
    path("validates/<str:transaccion_id>", ValidateTransactions.as_view()),
]

urlpatterns = [
    path(MICROSERVICE_VERSION, include(v1)),
]
