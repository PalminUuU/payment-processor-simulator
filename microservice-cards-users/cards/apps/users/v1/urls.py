from django.urls import path, include
from django.conf import settings
from cards.apps.users.v1.views import UsersView,LoginUserView

MICROSERVICE_VERSION = "v1/"


v1 = [
     path("users/login", LoginUserView.as_view(), name="login-user"),
     path("users", UsersView.as_view(), name="create_user"),
    path("users/<str:user_id>", UsersView.as_view(), name="user_detail"),
]

urlpatterns = [
    path(MICROSERVICE_VERSION, include(v1)),
]
