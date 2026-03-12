import sqlite3
import pandas as pd
import os
import glob

# Database Configuration
DB_PATH = 'electoral.db'
DATA_DIR = r"a:\Tarea 3\elecciones\x\locales\2017-2018\Resultados de Cómputos Distritales y Municipales\Cómputos Distritales y Municipales\municipales"

def create_connection():
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        return conn
    except Exception as e:
        print(f"Error connecting to DB: {e}")
    return None

def create_schema(conn):
    cursor = conn.cursor()
    
    # Municipios
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS municipios (
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL
    )
    ''')
    
    # Secciones
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS secciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        municipio_id INTEGER,
        numero INTEGER,
        FOREIGN KEY (municipio_id) REFERENCES municipios (id),
        UNIQUE(municipio_id, numero)
    )
    ''')
    
    # Casillas
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS casillas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        seccion_id INTEGER,
        tipo TEXT,
        FOREIGN KEY (seccion_id) REFERENCES secciones (id),
        UNIQUE(seccion_id, tipo)
    )
    ''')
    
    # Partidos / Coaliciones (Dynamic)
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS partidos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        siglas TEXT UNIQUE,
        nombre TEXT,
        es_coalicion BOOLEAN DEFAULT 0
    )
    ''')
    
    # Resultados
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS resultados (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        casilla_id INTEGER,
        partido_id INTEGER,
        votos INTEGER,
        FOREIGN KEY (casilla_id) REFERENCES casillas (id),
        FOREIGN KEY (partido_id) REFERENCES partidos (id)
    )
    ''')
    
    # Metadata for file tracking
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS carga_archivos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        archivo TEXT UNIQUE,
        fecha_carga TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    conn.commit()
    print("Schema created successfully.")

def get_or_create_municipio(conn, id_mun, nombre):
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM municipios WHERE id = ?", (id_mun,))
    row = cursor.fetchone()
    if row:
        return row[0]
    else:
        cursor.execute("INSERT INTO municipios (id, nombre) VALUES (?, ?)", (id_mun, nombre))
        conn.commit()
        return id_mun

def get_or_create_seccion(conn, municipio_id, numero):
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM secciones WHERE municipio_id = ? AND numero = ?", (municipio_id, numero))
    row = cursor.fetchone()
    if row:
        return row[0]
    else:
        cursor.execute("INSERT INTO secciones (municipio_id, numero) VALUES (?, ?)", (municipio_id, numero))
        conn.commit()
        return cursor.lastrowid

def get_or_create_casilla(conn, seccion_id, tipo):
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM casillas WHERE seccion_id = ? AND tipo = ?", (seccion_id, tipo))
    row = cursor.fetchone()
    if row:
        return row[0]
    else:
        cursor.execute("INSERT INTO casillas (seccion_id, tipo) VALUES (?, ?)", (seccion_id, tipo))
        conn.commit()
        return cursor.lastrowid

def get_or_create_partido(conn, siglas):
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM partidos WHERE siglas = ?", (siglas,))
    row = cursor.fetchone()
    if row:
        return row[0]
    else:
        # Determine if it's a coalition (basic heuristic: contains '_' or 'CC' or 'CO')
        es_coalicion = 1 if ('_' in siglas or 'CC' in siglas or 'CO' in siglas) else 0
        cursor.execute("INSERT INTO partidos (siglas, nombre, es_coalicion) VALUES (?, ?, ?)", (siglas, siglas, es_coalicion))
        conn.commit()
        return cursor.lastrowid

def process_file(conn, file_path):
    filename = os.path.basename(file_path)
    cursor = conn.cursor()
    
    # Check if already processed
    cursor.execute("SELECT id FROM carga_archivos WHERE archivo = ?", (filename,))
    if cursor.fetchone():
        print(f"Skipping {filename}, already processed.")
        return

    print(f"Processing {filename}...")
    try:
        df = pd.read_excel(file_path)
        # Standardize columns (strip spaces)
        df.columns = df.columns.str.strip()
        
        # Identification columns
        id_cols = ['ID_MUNICIPIO', 'MUNICIPIO', 'SECCION', 'TIPO CASILLA']
        # Vote columns (rest)
        vote_cols = [c for c in df.columns if c not in id_cols and c != 'EMITIDOS'] # Exclude Total
        
        for index, row in df.iterrows():
            mun_id = get_or_create_municipio(conn, row['ID_MUNICIPIO'], row['MUNICIPIO'])
            sec_id = get_or_create_seccion(conn, mun_id, row['SECCION'])
            cas_id = get_or_create_casilla(conn, sec_id, row['TIPO CASILLA'])
            
            for col in vote_cols:
                if col in row:
                    partido_id = get_or_create_partido(conn, col)
                    votos = row[col]
                    # Insert result
                    cursor.execute('''
                    INSERT INTO resultados (casilla_id, partido_id, votos)
                    VALUES (?, ?, ?)
                    ''', (cas_id, partido_id, votos))
        
        # Mark file as processed
        cursor.execute("INSERT INTO carga_archivos (archivo) VALUES (?)", (filename,))
        conn.commit()
        print(f"Finished {filename}")
        
    except Exception as e:
        print(f"Error processing {filename}: {e}")

def main():
    conn = create_connection()
    if conn:
        create_schema(conn)
        
        # Find all XLS/XLSX files
        files = glob.glob(os.path.join(DATA_DIR, "*.xls*"))
        print(f"Found {len(files)} files.")
        
        for f in files:
            process_file(conn, f)
            
        conn.close()
        print("Pipeline execution completed.")

if __name__ == '__main__':
    main()
