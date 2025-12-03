from bson import ObjectId
from datetime import datetime, timedelta
from django.conf import settings

from security.utils.logger_observer import LoggerObserver
from crypto.strategies.key_generators.asymmetric_strategy import RsaAsymmetricStrategy
from crypto.strategies.key_generators.symmetric_strategy import SymmetricStrategy
from crypto.tools.hmac_authentication import HmacAuthentication

from security.apps.lib.validators import is_valid_object_id
from security.apps.lib.redis_client import Redisclient
from security.apps.llaves.models.keys import GeneratedKeysModel

from security.apps.lib.exceptions import (
    ParameterValidationException,
    NotFoundKeyException
)


class KeysService:
    def __init__(self, logger: LoggerObserver) -> None:
        self.logger = logger
        self.redis_client = Redisclient(settings.REDIS_CANAL_LLAVES)
        self.ttl = int(settings.REDIS_TTL_EXPIRATION_MINUTES) * 60

    def generate_key_set(self) -> GeneratedKeysModel:
        self.logger.add_logger("GenerarLlavesView.get", "init", "info")
        keys_id = str(ObjectId())

        key_generator = RsaAsymmetricStrategy()
        public_key, private_key = key_generator.generate()
        key_generator = SymmetricStrategy()
        symmetric_key = key_generator.generate()
        hmac_auth = HmacAuthentication.generate_random_key()
        expiration = (datetime.now() + timedelta(minutes=self.ttl)).isoformat()

        self.logger.add_logger("GenerarLlavesView.get", "Llaves generadas, mapeando el modelo", "info")
        keys_model = GeneratedKeysModel(
            keys_id=keys_id,
            public_key=public_key,
            private_key=private_key,
            symmetric_key=symmetric_key,
            hmac_auth=hmac_auth,
            expiration=expiration,
        )

        self.logger.add_logger("GenerarLlavesView.get", "Modelo generado, almacenando llaves en redis", "info", keys_model.model_dump(by_alias=True))
        self.redis_client.set_json_with_ttl(keys_id, keys_model.model_dump(exclude={'keys_id'}))

        self.logger.add_logger("GenerarLlavesView.get", "Se almacenaron correctamente las llaves", "info")
        return keys_model

    def getKeys(self, keys_id: str):
        print("entrando getKeys")
        if (not is_valid_object_id(keys_id)):
            print("not valid is_valid_object_id getKeys")   
            raise ParameterValidationException('el accessId no es un identificador válido.')

        keys = self.redis_client.get_json(keys_id)
        print("keys", keys)   
        if not keys:
            raise NotFoundKeyException(
                'las llaves vencieron o el accessId es incorrecto'
            )

        keys_model = GeneratedKeysModel(keys_id=keys_id, **keys)
        return keys_model.model_dump(by_alias=True, exclude={'expiration'})