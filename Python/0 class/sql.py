# pip install psycopg2-binary

import psycopg2
from psycopg2.extras import RealDictCursor

conn = psycopg2.connect(
    dbname="your_database",
    user="postgres",
    password="Apple@123",
    host="localhost",
    port=5432,
)

cur = conn.cursor(cursor_factory=RealDictCursor)
SQL_QUERY = "select * from customer;"
cur.execute(SQL_QUERY)

db_results = cur.fetchall()

for db_record in db_results:
    print(db_record)

cur.close()
conn.close()
