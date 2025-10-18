import pandas as pd
import sqlite3
import os

def load():
    csv_path = "output/user_sales_summary.csv"
    db_path = "output/retail.db"

    df = pd.read_csv(csv_path)

    conn = sqlite3.connect(db_path)
    df.to_sql("user_sales_summary", conn, if_exists="replace", index=False)
    conn.close()

    print(f"[LOAD] Loaded summary to SQLite DB at {db_path}")

if __name__ == "__main__":
    load()
