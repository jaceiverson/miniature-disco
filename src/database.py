import sqlite3

import pandas as pd


def connect_to_db():
    return sqlite3.connect("main.db")


def close_db(db_connection: sqlite3.Connection) -> None:
    db_connection.close()


def save_df_as_table(
    df: pd.DataFrame,
    table_name: str,
    db_connection: sqlite3.Connection = None,
) -> bool:
    if db_connection is None:
        db_connection = connect_to_db()
    # print(db_connection)
    df.to_sql(table_name, db_connection, if_exists="replace")
    db_connection.close()


def read_df_from_db(
    table_name: str,
    db_connection: sqlite3.Connection = None,
) -> pd.DataFrame:
    if db_connection is None:
        db_connection = connect_to_db()
    df = pd.read_sql_query(
        f"SELECT * FROM {table_name}", db_connection, index_col="index"
    )
    # print(df.shape)
    return df
