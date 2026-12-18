# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "f084574a-6dd4-4512-91bb-ce2c7b681f4f",
# META       "default_lakehouse_name": "SILVER_LH_DATAGOVERNANCE",
# META       "default_lakehouse_workspace_id": "3031c689-32e9-4cd7-9064-3e3e4e6ac2fc",
# META       "known_lakehouses": [
# META         {
# META           "id": "f084574a-6dd4-4512-91bb-ce2c7b681f4f"
# META         }
# META       ]
# META     },
# META     "warehouse": {
# META       "known_warehouses": []
# META     }
# META   }
# META }

# CELL ********************

%run LIB_Sim_Standardization

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# REF_Sim_Backfill - write sample reference data to the default lakehouse
from datetime import datetime
df = spark.createDataFrame([(1, "asset_a"), (2, "asset_b"), (3, "asset_c"), (4, "asset_d")], ["id", "asset_name"])
df = standardize_columns(df).withColumn("LOAD_TS", F.lit(datetime.now().isoformat()))
df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable("dbo.SimBackfill")
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

print("test")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
