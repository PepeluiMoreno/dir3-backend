import pandas as pd
import requests
from datetime import datetime
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models.models import UnidadOrganica, Oficina, EstadoEntidad

def get_current_record(db: Session, model, codigo: str):
    """Obtiene la versión actual (activa) de un registro."""
    return db.query(model).filter(model.codigo == codigo, model.valido_hasta == None).first()

def update_temporal_record(db: Session, model, new_data: dict):
    """Implementa la lógica de SCD Tipo 2: cierra la versión actual y crea una nueva si hay cambios."""
    codigo = new_data.get('codigo')
    current = get_current_record(db, model, codigo)
    
    now = datetime.utcnow()
    
    if current:
        # Comprobar si hay cambios significativos (excluyendo campos técnicos)
        has_changes = False
        for key, value in new_data.items():
            if getattr(current, key) != value:
                has_changes = True
                break
        
        if has_changes:
            # 1. Cerrar versión actual
            current.valido_hasta = now
            # 2. Crear nueva versión
            new_version = model(**new_data, valido_desde=now)
            db.add(new_version)
    else:
        # Registro nuevo
        new_version = model(**new_data, valido_desde=now)
        db.add(new_version)

def run_etl():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        print(f"[{datetime.now()}] Iniciando refresco semanal de DIR3...")
        
        # Simulación de carga de datos desde Excel
        # En producción: df = pd.read_excel(download_url)
        data_simulada = [
            {"codigo": "E00000001", "denominacion": "Ministerio de Ejemplo", "estado_id": 1},
            {"codigo": "O00000001", "denominacion": "Oficina de Prueba", "estado_id": 1}
        ]
        
        for item in data_simulada:
            if item['codigo'].startswith('E'):
                update_temporal_record(db, UnidadOrganica, item)
            else:
                update_temporal_record(db, Oficina, item)
        
        db.commit()
        print("Refresco completado con éxito.")
    except Exception as e:
        print(f"Error en el proceso ETL: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    run_etl()
