# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# CELL ********************

# LIB_Sim_Standardization - shared helper functions (no default lakehouse needed)
from pyspark.sql import functions as F
def standardize_columns(df): return df.select([F.col(c).alias(c.strip().upper()) for c in df.columns])
print("LIB_Sim_Standardization loaded")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
