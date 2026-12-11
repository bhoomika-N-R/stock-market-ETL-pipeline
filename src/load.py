import psycopg
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    connection = psycopg.connect(
        host=os.getenv("DB_HOST"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )
    return connection

def prepare_records(records):
    prepared_records = []
    for record in records:
        prepared_record = (
            record["symbol"],
            record["date"],
            record["open"],
            record["high"],
            record["low"],
            record["close"],
            record["volume"],
            record.get("daily_return_pct")
        )
        prepared_records.append(prepared_record)
    return prepared_records



def load_stock_records(records):

        if not records:
            print("No records to load.")
            return
        
        connection = get_db_connection()
        cursor = None

        try:
            prepared_records = prepare_records(records)
            cursor = connection.cursor()

            sql_query = """
                INSERT INTO stock_prices (
                    symbol, trade_date, open, high, low,
                    close, volume, daily_return_pct
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (symbol, trade_date)
                DO UPDATE SET
                    open = EXCLUDED.open,
                    high = EXCLUDED.high,
                    low = EXCLUDED.low,
                    close = EXCLUDED.close,
                    volume = EXCLUDED.volume,
                    daily_return_pct = EXCLUDED.daily_return_pct;
            """
            cursor.executemany(sql_query, prepared_records)
            connection.commit()

            print(f"Succesfully loaded {len(prepared_records)} records")

        except Exception:
            connection.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()

            connection.close()
