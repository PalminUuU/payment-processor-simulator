from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from cards.apps.users.v1.schemas import UserCreateRequest, UserUpdateRequest
from cards.apps.users.v1.services.users_services import UserService
from cards.utils.error_handler import handle_error
from cards.utils.custom_errors import BadRequestError

class UsersView(APIView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.service = UserService()

    def post(self, request):
        try:
            data = UserCreateRequest(**request.data)
            user = self.service.create_user(data)
            return Response(user, status=status.HTTP_201_CREATED)
        except Exception as e:
            return handle_error(e)

    def get(self, request, user_id):
        try:
            user = self.service.get_user(user_id)
            return Response(user, status=status.HTTP_200_OK)
        except Exception as e:
            return handle_error(e)

    def put(self, request, user_id):
        try:
            data = UserUpdateRequest(**request.data)
            result = self.service.update_user(user_id, data)
            return Response(result, status=status.HTTP_200_OK)
        except Exception as e:
            return handle_error(e)

    def delete(self, request, user_id):
        try:
            result = self.service.delete_user(user_id)
            return Response(result, status=status.HTTP_200_OK)
        except Exception as e:
            return handle_error(e)
        
class LoginUserView(APIView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.service = UserService()

    def post(self, request, *args, **kwargs):
        try:
            correo = request.data.get("correo")
            contrasena = request.data.get("password")
            if not correo or not contrasena:
                raise BadRequestError("Correo y contraseña son obligatorios.")
            user_data = self.service.login_user(correo, contrasena)
            return Response(user_data, status=status.HTTP_200_OK)
        except Exception as e:
            return handle_error(e)