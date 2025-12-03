import redis
import json
from typing import Any
from django.conf import settings
from pymongo import MongoClient

# Configura la conexión con MongoDB
MONGO_USER = settings.DB_USER
MONGO_PASS = settings.DB_PASS
MONGO_DB_NAME = settings.DB_NAME
MONGO_HOST = settings.DB_HOST
MONGO_PORT = int(settings.DB_PORT)
MONGO_TLS = settings.DB_TLS
MONGO_TLS_CA_FILE = settings.DB_TLS_CA_FILE
MONGO_RETRY_WRITES = settings.DB_RETRY_WRITES
MONGO_REPLICA_SET = settings.DB_REPLICA_SET

uri = f"mongodb://{MONGO_HOST}:{MONGO_PORT}/?directConnection=true"

mongo_client = MongoClient(uri)
db = mongo_client[MONGO_DB_NAME]


class RedisClient:

    def __init__(self, canal=0) -> None:
        self.redis_client = redis.Redis(
            charset="utf-8", decode_responses=True, host=settings.REDIS_HOST
        )
        self.redis_client.select(settings.REDIS_CANAL_NOTIFICACIONES)

        self.ttl = settings.REDIS_TTL_EXPIRATION_SECONDS

    def set_json(self, key: str, data: Any):
        pipe = self.redis_client.pipeline()
        pipe.execute_command("JSON.SET", key, ".", json.dumps(data))
        pipe.execute()

    def set_json_with_ttl(self, key: str, data: Any, ttl: int):
        pipe = self.redis_client.pipeline()
        pipe.execute_command("JSON.SET", key, ".", json.dumps(data))
        pipe.expire(key, ttl)
        pipe.execute()

    def get_json(self, key: str):
        json_data = self.redis_client.execute_command("JSON.GET", key)
        if json_data:
            return json.loads(json_data)
        return None

    def get_all(self):
        keys = self.redis_client.keys()
        data = []
        for key in keys:
            data.append(self.get_json(key))
        return data
