from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    DATABASE_URL: str
    cors_allowed_origin: list[str]

def get_settings():
    return Settings(
        DATABASE_URL ="postgresql+psycopg://postgres:simplepass123@localhost:5433/postgres",
        cors_allowed_origin = ["http://localhost:3000", "http://192.168.128.1:3000", "http://localhost:8080"],
        
    )