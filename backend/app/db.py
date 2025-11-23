from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy import text
from .config import DATABASE_URL

engine = create_engine(DATABASE_URL, echo=False)

def create_database_with_sql():
    try:
        postgres_url = DATABASE_URL.replace("/test_rem_db", "/postgres")
        postgres_engine = create_engine(postgres_url, echo=False, isolation_level="AUTOCOMMIT")
        
        with postgres_engine.connect() as conn:
            # Check if database exists
            result = conn.execute(text("SELECT 1 FROM pg_database WHERE datname = 'test_rem_db'"))
            if result.fetchone():
                print("INFO: Database 'test_rem_db' already exists.")
                return True
            
            # Create database
            conn.execute(text("CREATE DATABASE test_rem_db"))
            print("INFO: Database 'test_rem_db' created successfully using SQL script.")
            return True
            
    except Exception as e:
        print(f"ERROR: Failed to create database with SQL: {e}")
        return False



def init_db():
    try:
        if not create_database_with_sql():
            print("WARNING: No pudo crear la base de datos.")
        
        SQLModel.metadata.create_all(engine)
        print("INFO: Base de datos inicializada correctamente.")
        
    except UnicodeDecodeError as e:
        print(f"ERROR: Codificación UTF-8 de PostgreSQL: {e}")
        
    except Exception as e:
        print(f"INFO: La inicialización de la base de datos falló: {e}")

def get_session():
    with Session(engine) as session:
        yield session
