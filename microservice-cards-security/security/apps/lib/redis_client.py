import redis
import json
from typing import Any
from django.conf import settings

class Redisclient:
    def __init__(self, canal=0) -> None:
        self.redis_client = redis.Redis(
            charset="utf-8",
            port=settings.REDIS_PORT,
            decode_responses=True,
            host=settings.REDIS_HOST,
        )
        self.redis_client.select(canal)
        self.ttl = int(settings.REDIS_TTL_EXPIRATION_MINUTES) * 60

    def set_json(self, key: str, data: Any):
        pipe = self.redis_client.pipeline()
        pipe.execute_command('JSON.SET', key, '.', json.dumps(data))
        pipe.execute()

    def set_json_with_ttl(self, key: str, data: Any):
      try:
        pipe = self.redis_client.pipeline()
        pipe.execute_command('JSON.SET', key, '.', json.dumps(data))
        pipe.expire(key, self.ttl)
        pipe.execute()
      except Exception as e:
        print(f"[ERROR Redisclient.set_json_with_ttl] {e}")
        raise

    def get_json(self, key: str):
      try: 
        json_data = self.redis_client.execute_command('JSON.GET', key)
        if json_data:
            return json.loads(json_data)
        return None
      except Exception as e:
        print(f"[ERROR Redisclient.set_json_with_ttl] {e}")
        raise
    
    def get_all(self):
        keys = self.redis_client.keys()
        data = []
        for key in keys:
            data.append(self.get_json(key))
        return data
