from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.database import get_db
from app.models.models import UnidadOrganica, Oficina

app = FastAPI(title="DIR3 API", description="API para consulta del Directorio Común de Administraciones Públicas")

@app.get("/unidades", response_model=List[dict])
def read_unidades(
    codigo: Optional[str] = None, 
    historico: bool = False, 
    db: Session = Depends(get_db)
):
    query = db.query(UnidadOrganica)
    
    if codigo:
        query = query.filter(UnidadOrganica.codigo == codigo)
    
    if not historico:
        # Por defecto solo devolvemos los registros actuales
        query = query.filter(UnidadOrganica.valido_hasta == None)
        
    return [u.__dict__ for u in query.all()]

@app.get("/oficinas", response_model=List[dict])
def read_oficinas(
    codigo: Optional[str] = None, 
    historico: bool = False, 
    db: Session = Depends(get_db)
):
    query = db.query(Oficina)
    
    if codigo:
        query = query.filter(Oficina.codigo == codigo)
    
    if not historico:
        query = query.filter(Oficina.valido_hasta == None)
        
    return [o.__dict__ for o in query.all()]

@app.get("/unidades/{codigo}/historial")
def get_unidad_historial(codigo: str, db: Session = Depends(get_db)):
    versiones = db.query(UnidadOrganica).filter(
        UnidadOrganica.codigo == codigo
    ).order_by(UnidadOrganica.valido_desde.desc()).all()
    
    if not versiones:
        raise HTTPException(status_code=404, detail="Unidad no encontrada")
    return versiones
