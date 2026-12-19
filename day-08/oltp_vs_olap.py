import sqlite3 
import time 
import duckdb 
import numpy as np 
import pandas as pd 

n = 1_000_000 

rng = np.random.default_rng(42) 
df = pd.DataFrame({
    'order_id': np.arange(n),
    'customer_id': rng.integers(1, 50_000, n),
    'amount': rng.integers(100, 5000, n),
    'city': rng.choice(['Chennai', 'Bengaluru', 'Mumbai', 'Delhi'], n),
})

lite = sqlite3.connect(':memory:')
df.to_sql('orders', lite, index=False)
lite.execute('CREATE INDEX idx_order ON orders(order_id)')
duck = duckdb.connect() 
duck.sql('CREATE TABLE orders AS SELECT * FROM df')


def timed(label, fn): 
    start = time.perf_counter() 
    fn()
    print(f'{label}: {time.perf_counter() - start:.4f} s')

lookup = 'SELECT * FROM orders WHERE order_id = 123456'
report = 'SELECT city, SUM(amount) FROM orders GROUP BY city'

timed('SQLite lookup', lambda: lite.execute(lookup).fetchall())
timed('DuckDB lookup', lambda: duck.sql(lookup).fetchall())
timed('SQLite report', lambda: lite.execute(report).fetchall())
timed('DuckDB report', lambda: duck.sql(report).fetchall())