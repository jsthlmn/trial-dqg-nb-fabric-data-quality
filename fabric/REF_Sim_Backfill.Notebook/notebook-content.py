# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "6f073f4d-eec8-430b-8396-1eca213c503d",
# META       "default_lakehouse_name": "SILVER_LH_DATAGOVERNANCE",
# META       "default_lakehouse_workspace_id": "ccec8a61-c506-4113-a16c-bebdfa934d9b",
# META       "known_lakehouses": [
# META         {
# META           "id": "6f073f4d-eec8-430b-8396-1eca213c503d"
# META         }
# META       ]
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
df = spark.createDataFrame([(1, "asset_a"), (2, "asset_b"), (3, "asset_c")], ["id", "asset_name"])
df = standardize_columns(df).withColumn("LOAD_TS", F.lit(datetime.now().isoformat()))
df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable("dbo.SimBackfill")
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
