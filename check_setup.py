import sys
import duckdb
import pandas as pd
import pandera as pa

assert sys.version_info >= (3, 11), "Python 3.11+ required"
print("Python:", sys.version.split()[0])
print("duckdb:", duckdb.__version__)
print("pandas:", pd.__version__)
print("pandera:", pa.__version__)
print("Setup OK")
