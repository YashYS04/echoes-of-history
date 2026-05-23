from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker, Session
from core.config import get_settings
try:
    from supabase import create_client, Client
except ImportError:
    create_client = None
    Client = object

def get_db_url():
    """Get database URL from environment"""
    url = get_settings().database_url
    if url.startswith("postgresql://"):
        return url.replace("postgresql://", "postgresql+psycopg://", 1)
    return url

def get_supabase_client() -> Client | None:
    """Get Supabase client"""
    settings = get_settings()
    if create_client is None or not settings.supabase_url or not settings.supabase_anon_key:
        return None
    return create_client(settings.supabase_url, settings.supabase_anon_key)

def get_supabase_admin_client() -> Client | None:
    """Get privileged Supabase client. Never expose this key to the frontend."""
    settings = get_settings()
    if create_client is None or not settings.supabase_url or not settings.supabase_service_role_key:
        return None
    return create_client(settings.supabase_url, settings.supabase_service_role_key)

def get_db() -> Session | None:
    """Get SQLAlchemy session"""
    try:
        engine = create_engine(get_db_url())
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        return SessionLocal()
    except (ModuleNotFoundError, SQLAlchemyError):
        return None

# Global Supabase client
supabase = get_supabase_client()
supabase_admin = get_supabase_admin_client()
