import pandas as pd
import yaml
import logging
from scripts.logger_config import setup_logger
from scripts.utils import clean_data, transform_data, validate_data, generate_alerts
from scripts.db_connection import get_db_engine


setup_logger()
logging.info("ETL Pipeline Started")

try:
    # Load config
    with open("config/config.yaml", "r") as f:
        config = yaml.safe_load(f)

    data_file = config["paths"]["data_file"]
    db_config = config["database"]

    # Load CSV
    df = pd.read_csv(data_file)
    logging.info(f"Loaded {len(df)} records from {data_file}")

    # ETL steps
    df = clean_data(df)
    df = transform_data(df)
    validate_data(df)
    generate_alerts(df)

    # Load to MySQL
    engine = get_db_engine(
        username=db_config["username"],
        password=db_config["password"],
        host=db_config["host"],
        port=db_config["port"],
        database=db_config["database"]
    )
    df.to_sql("employee_data", con=engine, if_exists='append', index=False)
    logging.info("ETL Pipeline Completed Successfully!")
    print("✅ ETL Pipeline Completed Successfully!")

except Exception as e:
    logging.error(f"ETL Failed: {e}")
    raise