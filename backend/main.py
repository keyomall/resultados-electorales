from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
import os
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Sistema de Inteligencia Electoral", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'electoral.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Models
class Municipio(BaseModel):
    id: int
    nombre: str

class Partido(BaseModel):
    id: int
    siglas: str
    nombre: str
    es_coalicion: bool

class Resultado(BaseModel):
    partido: str
    votos: int

# Endpoints
@app.get("/")
def read_root():
    return {"status": "active", "system": "Electoral Intelligence Core"}

@app.get("/municipios", response_model=List[Municipio])
def get_municipios():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre FROM municipios")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.get("/partidos", response_model=List[Partido])
def get_partidos():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, siglas, nombre, es_coalicion FROM partidos")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.get("/resultados/municipio/{municipio_id}")
def get_resultados_municipio(municipio_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if municipio exists
    cursor.execute("SELECT nombre FROM municipios WHERE id = ?", (municipio_id,))
    mun = cursor.fetchone()
    if not mun:
        conn.close()
        raise HTTPException(status_code=404, detail="Municipio not found")
        
    # Aggregate votes by party for the municipality
    query = '''
    SELECT p.siglas, p.nombre, SUM(r.votos) as total_votos
    FROM resultados r
    JOIN casillas c ON r.casilla_id = c.id
    JOIN secciones s ON c.seccion_id = s.id
    JOIN partidos p ON r.partido_id = p.id
    WHERE s.municipio_id = ?
    GROUP BY p.id
    ORDER BY total_votos DESC
    '''
    cursor.execute(query, (municipio_id,))
    rows = cursor.fetchall()
    conn.close()
    
    return {
        "municipio": mun['nombre'],
        "resultados": [dict(row) for row in rows]
    }

@app.get("/resultados/distrito/federal/9")
def get_resultados_distrito_9():
    # Hardcoded IDs for the municipalities in Dist 9
    # Uruapan (103), Ziracuaretiro (112), Taretan (88), Tingambato (91), Nuevo Parangaricutiro (59)
    ids = [103, 112, 88, 91, 59]
    placeholders = ','.join('?' for _ in ids)
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = f'''
    SELECT p.siglas, p.nombre, SUM(r.votos) as total_votos
    FROM resultados r
    JOIN casillas c ON r.casilla_id = c.id
    JOIN secciones s ON c.seccion_id = s.id
    JOIN partidos p ON r.partido_id = p.id
    WHERE s.municipio_id IN ({placeholders})
    GROUP BY p.id
    ORDER BY total_votos DESC
    '''
    cursor.execute(query, ids)
    rows = cursor.fetchall()
    conn.close()
    
    return {
        "distrito": "09 Uruapan (Federal)",
        "municipios_incluidos": ["Uruapan", "Ziracuaretiro", "Taretan", "Tingambato", "Nuevo Parangaricutiro"],
        "resultados": [dict(row) for row in rows]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
