import pandas as pd
import logging

def generate_alerts(df):
    logging.info("Checking alerts")
    high_cpu = df[df['cpu_usage'] > 85]
    if not high_cpu.empty:
        print("🚨 ALERT: High CPU Usage Detected!")
        print(high_cpu[['name','cpu_usage']])
    logging.info("Alerts checked")