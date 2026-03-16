import pandas as pd
from db_connect import get_engine

def load_to_staging(df, table_name):
    print(f"Loading {table_name} into staging...")

    engine = get_engine()

    df.to_sql(
        name      = table_name,
        con       = engine,
        schema    = "staging",
        if_exists = "replace",   # wipes old data and reloads fresh
        index     = False
    )

    print(f"  ✅ staging.{table_name} loaded — {len(df)} rows")