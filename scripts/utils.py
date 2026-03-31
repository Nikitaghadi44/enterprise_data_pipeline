import logging

def clean_data(df):
    logging.info("Cleaning data...")
    df = df.drop_duplicates()
    df.fillna(0, inplace=True)
    return df

def transform_data(df):
    logging.info("Transforming data...")
    # Example transformation: calculate salary after bonus
    df['salary_after_bonus'] = df['salary'] * 1.1
    # Set CPU status
    df['cpu_status'] = df['cpu_usage'].apply(lambda x: "High" if x > 80 else "Medium" if x > 50 else "Low")
    return df

def validate_data(df):
    logging.info("Validating data...")
    if df.empty:
        raise ValueError("DataFrame is empty after cleaning!")

def generate_alerts(df):
    high_cpu = df[df['cpu_usage'] > 80]
    if not high_cpu.empty:
        logging.warning("High CPU Usage Detected!")
        logging.warning(high_cpu[['name', 'department', 'cpu_usage']])