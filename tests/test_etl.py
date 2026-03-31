import pandas as pd
from scripts.utils import clean_data, transform_data, validate_data

def test_etl():
    df = pd.read_csv("data/data_200_rows.csv")
    df = clean_data(df)
    df = transform_data(df)
    assert validate_data(df) == None
    print("✅ ETL Test Passed")

if __name__=="__main__":
    test_etl()