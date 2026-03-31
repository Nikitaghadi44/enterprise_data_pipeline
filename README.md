# Enterprise Data Pipeline Project

## Features

- Automated ETL pipeline (Python + Pandas)
- Data validation, transformation, and alerts
- Load data to MySQL
- Generate Excel report
- Power BI Dashboard
- Dockerized and Jenkins CI/CD

## How to Run

1. Install dependencies: `pip install -r requirements.txt`
2. Run ETL: `python scripts/etl_pipeline.py`
3. Generate report: `python scripts/generate_report.py`
4. Power BI: load MySQL or Excel and build dashboard

## Docker

- Build: `docker build -t data-pipeline .`
- Run: `docker-compose up --build`

## Jenkins

- Configure Jenkins pipeline with Jenkinsfile
