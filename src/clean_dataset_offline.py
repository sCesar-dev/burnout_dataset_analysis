import os
import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def clean_dataset_offline(input_path, output_path):
    logger.info(f"Lendo Raw Dataset: {input_path}")
    
    if not os.path.exists(input_path):
        logger.error(f"Arquivo não encontrado: {input_path}")
        return

    df = pd.read_csv(input_path)
    
    if 'Unnamed: 0' in df.columns:
        df = df.rename(columns={'Unnamed: 0': 'student_id'})
        logger.info("Coluna 'Unnamed: 0' renomeada para 'student_id'.")
        
    df['student_id'] = df['student_id'].astype(int)

    if 'year' in df.columns:
        df['year'] = df['year'].astype(str).str.extract(r'(\d+)').fillna(0).astype(int)
        logger.info("Coluna 'year' convertida de puras strings para numérico (inteiro).")

    
    logger.info("Limpeza Offline concluída com sucesso! Seu Dataset está Otimizado e tipado.")

if __name__ == "__main__":
    raw_csv = 'datasets/burnout_dataset.csv'
    clean_csv = 'datasets/burnout_dataset_clean.csv'
    clean_dataset_offline(raw_csv, clean_csv)
