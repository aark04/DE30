# Day 5: Configurable SQL Reports and Deduplication

Run SQL reports from .env against the warehouse, export CSV outputs to day-05/data/, and deduplicate tables with shared logging.

## Structure
The day includes deduplication and report SQL files, a shared logger, runner scripts, .env configuration, and ignored log and CSV output folders.

* Deduplication template (dedupe_latest.sql) and report queries in sql/report_queries/ (top_per_group.sql, running_total.sql, change_vs_previous.sql)

* Runner scripts (dedupe.py, run_reports.py) and shared configure_logger() helper in sql_logging/logging.py

* Environment config in .env (DB_PATH, REPORT_FILES) with generated .csv and .log outputs ignored in Git

## How to Run
Run the scripts below (and set REPORT_FILES in .env to choose which reports run):
python run_reports.py
python dedupe.py fact_sales transaction_id transaction_date
