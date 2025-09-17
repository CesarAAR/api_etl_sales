import pandas as pd 
import io
from model.user_connection import UserConnection


def etl_process(content:bytes)->dict:
    df = pd.read_csv(io.StringIO(content.decode("utf-8")))

    df = df.dropna()

    df = df.drop([
        "Row ID",
        "Ship Mode",
        "Customer ID",
        "Customer Name",
        "Segment",
        "Country",
        "City",
        "State",
        "Postal Code",
        "Region", 
        "Category",
        "Sub-Category"
        ],axis=1)
    
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    for col in ["order_date", "ship_date"]:
        df[col] = pd.to_datetime(df[col], errors="coerce").dt.date

    df = df.dropna(subset=["order_date", "ship_date"])

    db = UserConnection()
    try:
        db.bulk_insert(df.to_dict(orient="records"))
    finally:
        db.close()

    return {
        "num_records": len(df),
        "columns": df.columns.tolist()
    }
    