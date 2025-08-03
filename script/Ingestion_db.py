import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time 

logging.basicConfig(
    filename = "logs/ingestion_db.log",
    level = logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    filemode = "a"
)

engine = create_engine('sqlite:///inventory.db')

def ingest_db(df, table_name, engine, chunksize=1000):
    '''this func will ingest dataframe into database table'''
    df.to_sql(table_name, con=engine, if_exists='replace', index=False, chunksize=chunksize, method='multi')

def load_raw_data():
    '''this func will load csv as dataframe and ingest into db'''
    start = time.time()
    for file in os.listdir('data'):
        if '.csv' in file:
            df = pd.read_csv('data/'+file)
            print(df.shape)
            ingest_db(df, file[:-4], engine)
    end = time.time()
    total_time = (start - end)/60
    logging.info('---------Ingestion Complete-------')

    logging.info(f'\nTotal Time Taken:{total_time} minutes')

if __name__ == '__main__':
    load_raw_data()