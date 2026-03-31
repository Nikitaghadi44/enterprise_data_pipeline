from sqlalchemy import create_engine

def get_db_engine(username="root", password="root", host="localhost", port=3306, database="project_db"):
    """
    Returns a SQLAlchemy engine to connect to MySQL
    """
    connection_string = f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}"
    engine = create_engine(connection_string, echo=False)
    return engine