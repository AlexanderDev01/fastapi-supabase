from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Configuración de la base de datos
DATABASE_URL = "postgresql://postgres.hdpykmpzedrkekgynvlf:Sena2025*1206@aws-0-us-east-2.pooler.supabase.com:6543/postgres"

# Puedes usar el string de conexión completo que proporcionaste:
# "postgresql://postgres.pxiobtlujrpmbmyiebvm:[YOUR-PASSWORD]@aws-0-us-east-2.pooler.supabase.com:6543/postgres?pool_mode=transaction"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Definición del modelo de la tabla (ejemplo: 'items')
class Item(Base):
    __tablename__ = "Empleados" # Reemplaza con el nombre de tu tabla
    id = Column(Integer, primary_key=True)
    nombre = Column(String)
    foto = Column(String)
    salario = Column(Integer)

# Crea la tabla si no existe (opcional, para testear)
Base.metadata.create_all(bind=engine)

# Inicialización de la aplicación FastAPI
app = FastAPI()

# Endpoint para obtener todos los items
@app.get("/items/")
def read_items():
    db = SessionLocal()
    try:
        items = db.query(Item).all()
        return items
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()