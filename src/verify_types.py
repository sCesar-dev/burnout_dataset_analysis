import os
import pandas as pd
from sqlalchemy import create_engine, MetaData

DB_URL = os.getenv('DB_URL', "postgresql://postgres:28642003@localhost:5432/student_data")
CSV_PATH = 'datasets/burnout_dataset_clean.csv'

def analyze():
    print("=== LENDO CSV PARA INFERÊNCIA DO PANDAS ===")
    df = pd.read_csv(CSV_PATH)
    print("\n[ DTYPES NATURAIS DO PANDAS NO CSV ]")
    print(df.dtypes)
    
    print("\n[ CONTAGEM DE NULOS ]")
    nulos = df.isnull().sum()
    print(nulos[nulos > 0] if nulos.sum() > 0 else "Nenhum nulo detectado!")

    print("\n=== LENDO SCHEMA DO BANCO DE DADOS ===")
    engine = create_engine(DB_URL)
    metadata = MetaData()
    metadata.reflect(bind=engine)

    for table_name, table in metadata.tables.items():
        print(f"\n[ TABELA: {table_name.upper()} ]")
        for col in table.columns:
            print(f" - {col.name}: {col.type}")

if __name__ == "__main__":
    analyze()
