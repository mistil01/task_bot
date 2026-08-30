import json

from redis import Redis


class RedisCasheBackend:
    def __init__(self, redis_url: str, cashe_ttl_seconds: int | None = None):
        self.redis = Redis.from_url(redis_url, decode_responses=True)
        self.cashe_ttl_seconds = cashe_ttl_seconds

    def set(self, key: str, value: dict) -> None:
        self.redis.set(key, json.dumps(value), ex=self.cashe_ttl_seconds)

    def get(self, key: str) -> dict | None:
        value = self.redis.get(key)
        if value is not None:
            return json.loads(value)
        return None

    def delete(self, key: str) -> None:
        self.redis.delete(key)
