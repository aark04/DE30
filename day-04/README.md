# Day 4: CTEs and command-line reports

Run named SQL reports against the warehouse and export CSV outputs, with generated report CSVs ignored in Git.

## Structure

The day includes SQL report definitions, a report runner script with logging support, a logs folder, and an output folder for generated CSV files.

* Report SQL definitions for monthly revenue, order size bands, above-average customers, and top customers
* Report runner script and logging helper module
* Ignored log and report output folders created when running commands

## How to Run

Use the base command below with any of the report names that follow (and optionally pass `--out-dir` to choose another output folder name):

`python reports.py --report <report_name>`

* `monthly_revenue`
* `order_size_bands`
* `above_average_customers`
* `top_customers`