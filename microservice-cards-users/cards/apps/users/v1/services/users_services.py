from bson import ObjectId
from cards.utils.custom_errors import BadRequestError, InternalServerError
from cards.database.repositories import UserRepository
from cards.apps.users.v1.schemas import UserCreateRequest, UserUpdateRequest

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    def create_user(self, data: UserCreateRequest):
        try:
            user_dict = data.dict()

            existing = self.repo.collection.find_one({
                 "$or": [
                     {"correo": user_dict["correo"]},
                     {"telefono": user_dict["telefono"]}
                 ]
             })
            if existing:
                raise BadRequestError("Ya existe un usuario con ese correo o teléfono.")
            inserted = self.repo.create(user_dict)
            user_dict["_id"] = str(inserted)
            return {"mensaje":"usuario creado exitosamente", "idUsuario": str(inserted)}
        except Exception as e:
            raise InternalServerError(f"Error al crear usuario: {str(e)}")

    def get_user(self, user_id: str):
        try:
            if not ObjectId.is_valid(user_id):
                raise BadRequestError("ID de usuario inválido.")
            user = self.repo.get_by_id(ObjectId(user_id))
            if not user:
                raise BadRequestError("Usuario no encontrado.")
            user["idUsuario"] = str(user["_id"])
            user.pop("_id", None)
            user.pop("contrasena", None)
            return user
        except Exception as e:
            raise InternalServerError(f"Error al obtener usuario: {str(e)}")
        
    def update_user(self, user_id: str, data: UserUpdateRequest):
        try:
            if not ObjectId.is_valid(user_id):
                raise BadRequestError("ID de usuario inválido.")
            self.repo.update(ObjectId(user_id), data.dict(exclude_unset=True))
            return {"mensaje": "Usuario actualizado correctamente", "idUsuario": user_id}
        except Exception as e:
            raise InternalServerError(f"Error al actualizar usuario: {str(e)}")

    def delete_user(self, user_id: str):
        try:
            if not ObjectId.is_valid(user_id):
                raise BadRequestError("ID de usuario inválido.")
            self.repo.delete(ObjectId(user_id))
            return {"mensaje": "Usuario eliminado correctamente", "idUsuario": user_id}
        except Exception as e:
            raise InternalServerError(f"Error al eliminar usuario: {str(e)}")

    def login_user(self, correo: str, contrasena: str):
        try:
            user = self.repo.get_by_field("correo", correo)
            if not user or user.get("contrasena") != contrasena:
                raise BadRequestError("Credenciales inválidas.")
            return {
                "nombre": user.get("nombre"),
                "correo": user.get("correo"),
                "telefono": user.get("telefono")
            }
        except BadRequestError:
            raise
        except Exception as e:
            raise InternalServerError(f"Error al iniciar sesión: {str(e)}")
    