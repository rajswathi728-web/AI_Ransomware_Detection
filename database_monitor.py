import sqlite3
import os
import pandas as pd
from datetime import datetime, timedelta
import random

DB_PATH = os.path.join(os.path.dirname(__file__), "hospital.db")

def initialize_database():
    """Create hospital.db and patients table if it doesn't exist, add multiple patients"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # Create patients table
    c.execute('''
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER,
        gender TEXT,
        diagnosis TEXT,
        record_modified_at TEXT
    )
    ''')

    # Check if table already has records
    c.execute("SELECT COUNT(*) FROM patients")
    count = c.fetchone()[0]
    
    if count == 0:
        # Add 20 patients dynamically
        first_names = ["John","Jane","Robert","Emily","Michael","Linda","William","Patricia","David","Barbara"]
        last_names = ["Smith","Johnson","Brown","Davis","Wilson","Taylor","Anderson","Thomas","Jackson","White"]
        diagnoses = ["Flu","Fever","Diabetes","Asthma","Hypertension","Allergy","Heart Disease","Pregnancy","Malaria","COVID-19"]
        genders = ["M","F"]
        
        for i in range(1, 21):  # 20 patients
            name = random.choice(first_names) + " " + random.choice(last_names)
            age = random.randint(20, 80)
            gender = random.choice(genders)
            diagnosis = random.choice(diagnoses)
            record_time = (datetime.now() - timedelta(minutes=random.randint(0, 120))).strftime("%Y-%m-%d %H:%M")
            
            c.execute('''
            INSERT INTO patients (id, name, age, gender, diagnosis, record_modified_at)
            VALUES (?, ?, ?, ?, ?, ?)
            ''', (i, name, age, gender, diagnosis, record_time))
    
    conn.commit()
    conn.close()

def monitor_database(previous_df=None):
    """Check current database state and return new changes"""
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM patients", conn)
    conn.close()
    
    changes = pd.DataFrame()
    if previous_df is not None:
        # Compare current DB with previous snapshot to find new changes
        changes = df[~df.apply(tuple,1).isin(previous_df.apply(tuple,1))]
    
    return df, changes