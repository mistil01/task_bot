from dataclasses import dataclass



@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    redis_url: str
    cache_till_seconds: int
    cache_task_key: str
    cache_category_key: str
    cors_allowed_origins: list[str]

def get_settings() -> Settings:
    return Settings(
        DATABASE_URL="postgresql+psycopg2://postgres:admin@localhost:15432/postgres",
        redis_url="redis://localhost:6379/0",
        cache_till_seconds=3600,
        cache_task_key="cache_task_list",
        cache_category_key="cache_category_list",
        cors_allowed_origins=["http://localhost:3000"]
    )

