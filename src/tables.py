import pandas as pd

from database import save_df_as_table


def save_dimension_tables(df: pd.DataFrame) -> None:
    table_1 = (
        df[["branch", "city"]]
        .copy()
        .drop_duplicates()
        .sort_values("branch")
        .reset_index(drop=True)
    )
    save_df_as_table(table_1, "branches")
    table_2 = (
        df["product_line"].copy().drop_duplicates().sort_values().reset_index(drop=True)
    )
    save_df_as_table(table_2, "products")


def save_full_table(df: pd.DataFrame) -> None:
    save_df_as_table(df, "all_data")


def save_both(df: pd.DataFrame) -> None:
    save_dimension_tables(df)
    save_full_table(df)
