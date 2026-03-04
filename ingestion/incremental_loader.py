import os
import pandas as pd
from sqlalchemy import create_engine, text
from datetime import datetime

# -------------------------------------------------------------------
# DATABASE CONNECTION (NO HARDCODED CREDENTIALS)
# -------------------------------------------------------------------

DB_URL = os.getenv("DB_URL")

if not DB_URL:
    raise ValueError("DB_URL environment variable not set.")

engine = create_engine(DB_URL)


# -------------------------------------------------------------------
# WATERMARK LOGIC
# -------------------------------------------------------------------

def get_watermark():
    """
    Fetch last loaded timestamp for 'orders'.
    If not found, return very old date.
    """
    with engine.begin() as conn:
        result = conn.execute(text("""
            SELECT last_loaded_timestamp
            FROM metadata.watermark_control
            WHERE table_name = 'orders'
        """)).fetchone()

        if result is None or result[0] is None:
            return datetime(1900, 1, 1)

        return result[0]


def upsert_watermark(new_timestamp):
    """
    Insert or update watermark safely.
    """
    with engine.begin() as conn:
        conn.execute(text("""
            INSERT INTO metadata.watermark_control (table_name, last_loaded_timestamp)
            VALUES ('orders', :ts)
            ON CONFLICT (table_name)
            DO UPDATE SET last_loaded_timestamp = EXCLUDED.last_loaded_timestamp
        """), {"ts": new_timestamp})


# -------------------------------------------------------------------
# PIPELINE LOGGING
# -------------------------------------------------------------------

def log_pipeline(status, rows, start_time):
    with engine.begin() as conn:
        conn.execute(text("""
            INSERT INTO metadata.pipeline_runs
            (pipeline_name, start_time, end_time, status, rows_processed)
            VALUES ('orders_ingestion', :start, :end, :status, :rows)
        """), {
            "start": start_time,
            "end": datetime.now(),
            "status": status,
            "rows": rows
        })


# -------------------------------------------------------------------
# MAIN INGESTION LOGIC
# -------------------------------------------------------------------

def main():
    start_time = datetime.now()

    try:
        # File path inside Docker container
        file_path = "/opt/airflow/data/raw/orders_batch1.csv"

        df = pd.read_csv(file_path)

        # Ensure datetime format
        df['order_date'] = pd.to_datetime(df['order_date'])

        # Get last watermark
        last_watermark = get_watermark()

        # Filter incremental data
        incremental_df = df[df['order_date'] > last_watermark]

        if incremental_df.empty:
            print("No new records found.")
            log_pipeline("SUCCESS - NO NEW DATA", 0, start_time)
            return

        # Insert into Bronze layer
        incremental_df.to_sql(
            "orders",
            engine,
            schema="bronze",
            if_exists="append",
            index=False
        )

        # Update watermark using max incremental date
        new_watermark = incremental_df['order_date'].max()
        upsert_watermark(new_watermark)

        # Log success
        log_pipeline("SUCCESS", len(incremental_df), start_time)

        print(f"Loaded {len(incremental_df)} records successfully.")

    except Exception as e:
        print("Error:", e)
        log_pipeline("FAILED", 0, start_time)
        raise  # Important for Airflow failure detection


if __name__ == "__main__":
    main()