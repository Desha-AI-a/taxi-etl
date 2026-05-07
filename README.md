# NYC Taxi Data Pipeline Project

## Project Overview

This project is an end-to-end ETL Data Engineering Pipeline built using Docker, Apache Spark, Apache Airflow, Hadoop HDFS, and PostgreSQL.

The pipeline processes NYC Yellow Taxi trip data from CSV files, performs data transformation using Spark, orchestrates workflows using Airflow, and stores the final processed data in PostgreSQL as a Data Warehouse.

---

# Technologies Used

* Docker & Docker Compose
* Apache Airflow
* Apache Spark
* Hadoop HDFS
* PostgreSQL
* Python

---

# Project Architecture

CSV Dataset → Spark Processing → HDFS Storage → PostgreSQL Data Warehouse → Airflow Orchestration

---

# ETL Pipeline

## Extract

The pipeline extracts taxi trip data from:
data/yellow_taxi.csv

## Transform

Data transformations are performed using Apache Spark, including:

* Reading CSV files
* Cleaning missing values
* Filtering invalid records
* Processing trip data

## Load

The final processed data is loaded into PostgreSQL tables.

---

# Project Structure

```bash
TAXI PROJECT
│
├── airflow/
├── dags/
├── data/
│   └── yellow_taxi.csv
│
├── spark_jobs/
├── docker-compose.yml
├── spark_job.py
├── test_read.py
│
├── airflow.png
├── spark.png
├── hadoop.png
├── Diagram.png
└── DWH Schema Diagram.png
```

---

# Running the Project

## Start Docker Containers

```bash
docker compose up -d
```

---

# Airflow UI

Open:
http://localhost:8088

---

# Spark UI

Open:
http://localhost:8081

---

# HDFS UI

Open:
http://localhost:9870

---

# Validation Query

```sql
SELECT COUNT(*) FROM validation_table;
```

This query validates that the processed data has been successfully loaded into PostgreSQL.

---

# Airflow DAG

The Airflow DAG automates the ETL workflow execution and manages task orchestration.

Example DAG:

* Read Data
* Process Data
* Load Data

---

# Data Warehouse

PostgreSQL is used as a local Data Warehouse for storing processed taxi data.

---

# Screenshots Included

* Airflow DAG Execution
* Spark UI
* Hadoop HDFS UI
* Architecture Diagram
* DWH Schema Diagram

---

# Author

Data Engineering Pipeline Project
