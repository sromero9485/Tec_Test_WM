import os
import argparse

from time import time

import pandas as pd
from sqlalchemy import create_engine


def main(params):
    user = params.user
    password = params.password
    host = params.host 
    port = params.port 
    db = params.db
    table_name1 = params.table_name1
    table_name2 = params.table_name2
    table_name3 = params.table_name3

    csv_asign = '/workspaces/Tec_Test_WM/Source/Asignaturas.csv'
    csv_estud = '/workspaces/Tec_Test_WM/Source/estudiantes.csv'
    csv_inscrip = '/workspaces/Tec_Test_WM/Source/Inscripcion.csv'


    engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{db}')
    engine.connect()

    df_asing = pd.read_csv(csv_asign)
    df_stud = pd.read_csv(csv_estud)
    df_inscrip = pd.read_csv(csv_inscrip)


    df_asing.head(n=0).to_sql(name=table_name1, con=engine, if_exists='replace')
    df_stud.head(n=0).to_sql(name=table_name2, con=engine, if_exists='replace')
    df_inscrip.head(n=0).to_sql(name=table_name3, con=engine, if_exists='replace')

    df_asing.to_sql(name=table_name1, con=engine, if_exists='append')
    df_stud.to_sql(name=table_name2, con=engine, if_exists='append')
    df_inscrip.to_sql(name=table_name3, con=engine, if_exists='append')

    print("Finished ingesting data into the postgres database")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Ingest CSV data to Postgres')

    parser.add_argument('--user', required=True, help='user name for postgres')
    parser.add_argument('--password', required=True, help='password for postgres')
    parser.add_argument('--host', required=True, help='host for postgres')
    parser.add_argument('--port', required=True, help='port for postgres')
    parser.add_argument('--db', required=True, help='database name for postgres')
    parser.add_argument('--table_name1', required=True, help='name of the table where we will write the results to')
    parser.add_argument('--table_name2', required=True, help='name of the table where we will write the results to')
    parser.add_argument('--table_name3', required=True, help='name of the table where we will write the results to')

    args = parser.parse_args()

    main(args)