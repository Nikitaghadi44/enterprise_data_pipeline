from sqlalchemy import create_engine, text
import logging
from scripts.logger_config import setup_logger

# Setup logger
setup_logger()
logging.info("=====================================")
logging.info("Running SQL Queries from queries.sql")
logging.info("=====================================")

# MySQL Connection
engine = create_engine("mysql+pymysql://root:@Nikita665@localhost:3306/")

# Path to your SQL file
sql_file = "sql/queries.sql"

try:
    with open(sql_file, "r") as f:
        sql_commands = f.read().split(";")  # Split by semicolon to run multiple queries

    with engine.connect() as conn:
        for command in sql_commands:
            command = command.strip()
            if command:  # Skip empty lines
                conn.execute(text(command))
                logging.info(f"Executed SQL: {command[:50]}...")

    logging.info("All SQL queries executed successfully!")
    print("✅ SQL queries executed successfully!")

except Exception as e:
    logging.error(f"SQL execution failed: {e}")
    raise