import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus
import configparser


def connect_to_sql():
    config=configparser.ConfigParser()
    config.read(r'D:\DOWNLOADS\TEST 2\TEST\config.config')
    DRIVER = quote_plus(config['ssms']['DRIVER'])
    SERVER = config['ssms']['SERVER']
    DATABASE = config['ssms']['DATABASE']
    UID = quote_plus(config['ssms']['UID'])
    PWD = quote_plus(config['ssms']['PWD'])
    connect_str=f'mssql+pyodbc://{UID}:{PWD}@{SERVER}/{DATABASE}?driver={DRIVER}&Encrypt=no&TrustServerCertificate=yes'
    return create_engine(connect_str)

def insert_data(sql_engine,df,table_name):
    pandas_df=df.toPandas()
    pandas_df.to_sql(name=table_name,con=sql_engine,if_exists='replace',index=False)
    print(f'Data is inserted in to:{table_name}')


