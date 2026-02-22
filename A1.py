import sqlite3

database='basketball.sqlite'

conn=sqlite3.connect(database)
print('Opened database successfully')

import pandas as pd
tables=pd.read_sql("""SELECT *
                   FROM sqlite_master
WHERE type='table';""", conn)

print(tables)

table=pd.read_sql("""SELECT *
                  FROM Team;""", conn)

print(table)

name=pd.read_sql("""SELECT *
                 FROM Team
WHERE state='Los%';""", conn)
            
print(name)