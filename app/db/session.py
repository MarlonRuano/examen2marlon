from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import get_settings


settings = get_settings()

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Para tests: permite sobreescribir el engine y SessionLocal
def override_engine(new_engine):
	global engine, SessionLocal
	engine = new_engine
	SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
