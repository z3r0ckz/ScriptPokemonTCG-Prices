# excel_handler.py
import pandas as pd

def read_input(file_path):
    """Lee los Pokémon/carta a buscar desde Excel"""
    df = pd.read_excel(file_path)
    # Asume que la columna se llama "Nombre"
    return df['Nombre'].tolist()

def write_output(file_path, data):
    """Guarda los resultados en Excel"""
    df = pd.DataFrame(data)
    df.to_excel(file_path, index=False)
