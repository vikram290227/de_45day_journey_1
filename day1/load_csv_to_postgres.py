import pandas as pd
import psycopg2
from psycopg2.extras import execute_values

CSV_PATH = "/Users/vickysriram/de_45day_journey_1/day1/sample.csv"

def get_connection():
    return psycopg2.connect(
        dbname="de_bootcamp",
        host="localhost"
    )

def load_csv_to_postgres():
    print("Reading CSV...")
    df = pd.read_csv(CSV_PATH)

    # Convert datetime-like columns
    datetime_cols = ["ADMITTIME", "DISCHTIME", "DEATHTIME", "EDREGTIME", "EDOUTTIME"]
    for col in datetime_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # Convert all pandas/NumPy types to plain Python objects
    # and replace NaN with None (so psycopg2 treats them as NULL)
    df = df.astype(object).where(pd.notnull(df), None)

    # Build list of tuples (one tuple per row)
    rows = [tuple(row) for row in df.itertuples(index=False, name=None)]

    conn = get_connection()
    cur = conn.cursor()

    insert_query = """
        INSERT INTO medical.admissions (
            row_id,
            subject_id,
            hadm_id,
            admittime,
            dischtime,
            deathtime,
            admission_type,
            admission_location,
            discharge_location,
            insurance,
            language,
            religion,
            marital_status,
            ethnicity,
            edregtime,
            edouttime,
            diagnosis,
            hospital_expire_flag,
            has_chartevents_data
        ) VALUES %s
    """

    print(f"Inserting {len(rows)} rows into admissions...")
    execute_values(cur, insert_query, rows)

    conn.commit()
    cur.close()
    conn.close()

    print("✅ CSV data loaded into admissions table successfully!")

if __name__ == "__main__":
    load_csv_to_postgres()
