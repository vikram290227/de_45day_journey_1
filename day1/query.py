import psycopg2

conn = psycopg2.connect(
    dbname="de_bootcamp",
    host="localhost"
)
cur = conn.cursor()

query = """
SELECT subject_id, hadm_id, admittime
FROM medical.admissions
WHERE admission_type = 'EMERGENCY'
LIMIT 10;
"""

cur.execute(query)
rows = cur.fetchall()

for r in rows:
    print(r)
