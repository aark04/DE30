# Day 1: Python & Pandas ETL Pipeline

An end-to-end ETL script that extracts raw CSV data, cleans and transforms the records using pandas, and loads the output into a Parquet file.

## Dataset
* **Source:** [Retail Store Sales (Dirty for Data Cleaning) on Kaggle](https://www.kaggle.com/datasets/ahmedmohamed2003/retail-store-sales-dirty-for-data-cleaning)

## How to Run
1. Activate your virtual environment and install dependencies (`pip install -r requirements.txt`).
2. Set `INPUT_PATH` and `OUTPUT_PATH` in a local `.env` file.
3. Run `python day-01/src/etl.py`.
