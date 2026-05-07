import os
import logging
import pandas as pd
from sqlalchemy import create_engine, MetaData
from sqlalchemy.dialects.postgresql import insert

# Setup Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Configurations
DB_URL = os.getenv('DB_URL', "postgresql://postgres:28642003@localhost:5432/student_data")
CSV_PATH = 'datasets/burnout_dataset_clean.csv'
CHUNK_SIZE = 10000

engine = create_engine(DB_URL)
metadata = MetaData()

# Define explicit dtypes to lock memory consumption during read_csv
CHUNK_DTYPES = {
    'student_id': 'int32',
    'age': 'int32',
    'gender': 'category',
    'course': 'category',
    'year': 'int32', 
    'daily_study_hours': 'float32',
    'daily_sleep_hours': 'float32',
    'screen_time_hours': 'float32',
    'stress_level': 'category',
    'anxiety_score': 'int32',
    'depression_score': 'int32',
    'academic_pressure_score': 'int32',
    'financial_stress_score': 'int32',
    'social_support_score': 'int32',
    'physical_activity_hours': 'float32',
    'sleep_quality': 'category',
    'attendance_percentage': 'float32',
    'cgpa': 'float32',
    'internet_quality': 'category',
    'burnout_level': 'category'
}

# Global Cache to eliminate N+1 queries for Courses
COURSES_MAP = {}
COURSES_CACHE_LOADED = False

def init_db_metadata():
    """Reflect database tables to ensure they exist before inserting data."""
    try:
        metadata.reflect(bind=engine)
        logger.info("Database tables reflected successfully.")
        return True
    except Exception as e:
        logger.error(f"Failed to connect to database or reflect tables: {e}")
        return False

def get_courses_map():
    """Load the mapping of courses from the Database just once"""
    global COURSES_MAP, COURSES_CACHE_LOADED
    if not COURSES_CACHE_LOADED:
        courses_table = metadata.tables.get('course')
        with engine.connect() as conn:
            res = conn.execute(courses_table.select()).fetchall()
            for row in res:
                COURSES_MAP[row.course_name] = row.course_id
        COURSES_CACHE_LOADED = True
    return COURSES_MAP

def insert_courses(df):
    """Inserts only new courses using a global cache and returns updated map."""
    courses_map = get_courses_map()
    
    # Identify unique courses in the current chunk 
    unique_courses = df['course'].dropna().unique()
    
    # Filter courses that are not yet in our global cache
    new_courses = [c for c in unique_courses if c not in courses_map]
    
    if new_courses:
        courses_table = metadata.tables.get('course')
        # Bulk insert new courses
        insert_data = [{'course_name': c} for c in new_courses]
        
        with engine.connect() as conn:
            ins = insert(courses_table).values(insert_data)
            # Retornamos os IDs das novas tuplas para atualizar o cache sem novo SELECT
            ins = ins.on_conflict_do_nothing(index_elements=['course_name']).returning(courses_table.c.course_id, courses_table.c.course_name)
            
            result = conn.execute(ins).fetchall()
            conn.commit()
            
            # Update cache in memory memory with the newly fetched PKs
            for row in result:
                courses_map[row.course_name] = row.course_id
                
    return courses_map


def process_chunk(df):
    df = df.dropna(subset=['student_id'])
    
    # 1. Map Course IDs via Cache
    courses_map = insert_courses(df)
    df['course_id'] = df['course'].map(courses_map).astype('Int64')
    df = df.dropna(subset=['course_id']) # Safety drop
    
    # 2. Prepare DataFrames
    df = df.rename(columns={'year': 'year_of_study'})
    
    students_table = metadata.tables.get('student')
    student_cols = [c.name for c in students_table.c if c.name in df.columns]
    
    student_metrics_table = metadata.tables.get('student_metric')
    metrics_cols = [c.name for c in student_metrics_table.c if c.name in df.columns]
    
    students_records = df[student_cols].to_dict(orient='records')
    metrics_records = df[metrics_cols].to_dict(orient='records')
    
    with engine.connect() as conn:
        # Insert students bulk
        stmt_students = insert(students_table).on_conflict_do_nothing(index_elements=['student_id'])
        conn.execute(stmt_students, students_records)
        
        # Insert metrics bulk
        stmt_metrics = insert(student_metrics_table).on_conflict_do_nothing(index_elements=['student_id'])
        conn.execute(stmt_metrics, metrics_records)
        
        conn.commit()


def run_pipeline():
    logger.info("Starting ETL Pipeline...")
    
    if not os.path.exists(CSV_PATH):
        logger.error(f"Dataset not found at: {CSV_PATH}")
        return

    if not init_db_metadata():
        return

    try:
        chunk_iter = pd.read_csv(CSV_PATH, chunksize=CHUNK_SIZE, dtype=CHUNK_DTYPES)
        for i, chunk in enumerate(chunk_iter, start=1):
            logger.info(f"Processing chunk {i}...")
            process_chunk(chunk)
            
        logger.info("ETL Pipeline completed successfully!")
    except Exception as e:
        logger.error(f"Error during ETL process: {str(e)}")


if __name__ == "__main__":
    run_pipeline()
