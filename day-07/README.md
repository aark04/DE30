# Day 07 — Sales Cleaning Pipeline

A script that reads raw sales data, validates required columns, applies the `transform` logic from Day 06, and writes a cleaned output file. It also includes unit tests for the transformation behavior.

## Structure

* **`config.py`**: Loads environment settings and defines the required column list.
* **`pipeline.py`**: Runs the extraction, column checks, `transform` call, and output writing.
* **`tests/test_transform.py`**: Checks snake_case column naming, duplicate removal, and date column typing.
* **`pytest.ini`**: Sets up test discovery and import paths for local test runs.
* **`README.md`**: Explains the module and how to run it.

## How to Run

### Run the pipeline

```bash
python pipeline.py

# Pass input output options directly from command line:
python pipeline.py --input <source> --output <destination>

# Run the tests
pytest
```