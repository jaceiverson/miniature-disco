import pandas as pd


def get_data() -> pd.DataFrame:
    return pd.read_csv("data/supermarket_sales.csv")


def clean(df: pd.DataFrame) -> pd.DataFrame:
    new_column_names = {
        "Invoice ID": "invoice_id",
        "Branch": "branch",
        "City": "city",
        "Customer type": "customer_type",
        "Gender": "gender",
        "Product line": "product_line",
        "Unit price": "unit_price",
        "Quantity": "quantity",
        "Tax 5%": "tax_5_percent",
        "Total": "total",
        "Date": "date",
        "Time": "time",
        "Payment": "payment",
        "cogs": "cost_of_goods_sold",
        "gross margin percentage": "gross_margin",
        "gross income": "gross_income",
        "Rating": "customer_rating",
    }
    df.rename(columns=new_column_names, inplace=True)
    # date columns
    df["date"] = pd.to_datetime(df["date"])
    return df


def main() -> pd.DataFrame:
    df = get_data()
    return clean(df)


if __name__ == "__main__":
    main()
