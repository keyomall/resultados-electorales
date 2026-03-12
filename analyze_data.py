import pandas as pd
import os

# Path to the file
file_path = r"a:\Tarea 3\elecciones\x\locales\2017-2018\Resultados de Cómputos Distritales y Municipales\Cómputos Distritales y Municipales\municipales\103, URUAPAN.xls"

print(f"Analyzing file: {file_path}")

try:
    # Read the Excel file
    # Using 'xlrd' for .xls files
    df = pd.read_excel(file_path, engine='xlrd')
    
    print("\n--- Columns ---")
    print(df.columns.tolist())
    
    print("\n--- First 5 Rows ---")
    print(df.head())
    
    print("\n--- Data Types ---")
    print(df.dtypes)
    
except Exception as e:
    print(f"Error reading file: {e}")
