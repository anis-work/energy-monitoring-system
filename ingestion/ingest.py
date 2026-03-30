import pandas as pd
from sqlalchemy import create_engine
import time
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///../backend/energy_db.db")
CSV_FILE = '../Energy_consumption_dataset_for_Company1.csv'

def ingest_data():
    print(f"Connecting to Database at {DATABASE_URL}")
    engine = create_engine(DATABASE_URL)
    
    print(f"Reading data from {CSV_FILE}...")
    chunksize = 1000
    try:
        for chunk in pd.read_csv(CSV_FILE, chunksize=chunksize):
            # Rename columns to match database schema
            chunk = chunk.rename(columns={
                'Meter Name': 'meter_name',
                'Energy': 'energy_kwh',
                'Datetime': 'timestamp'
            })
            
            # Convert timestamp to datetime object
            chunk['timestamp'] = pd.to_datetime(chunk['timestamp'], format='%d/%m/%Y %H:%M')
            
            # Add default anomaly flag
            chunk['is_anomaly'] = 0
            
            # Write directly to the TimescaleDB energy_readings table
            chunk.to_sql('energy_readings', con=engine, if_exists='append', index=False)
            
            print(f"Successfully ingested {len(chunk)} records into TimescaleDB.")
            time.sleep(1) # simulate real-time streaming delay
            
    except FileNotFoundError:
        print(f"Error: {CSV_FILE} not found. Please ensure the dataset is in the parent directory.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    ingest_data()
