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

# SYS_Sim_Mart - build mart table from DATAGOVERNANCE into METADATAMART
vl = notebookutils.variableLibrary.getLibrary("VL_Sim_DataGovernance")  # ✅ read environment values from Variable Library
DG_LH = f"{vl.DG_WORKSPACE_NAME}.{vl.LH_DATAGOVERNANCE_NAME}"  # ✅
MART_LH = f"{vl.DG_WORKSPACE_NAME}.{vl.LH_METADATAMART_NAME}"  # ✅
SOURCE_TABLE = f"{DG_LH}.dbo.SimBackfill"  # ✅ was hard-coded SIM_PROD_WS_P_DATAGOVERNANCE
TARGET_TABLE = f"{MART_LH}.dbo.SimMart"  # ✅ was hard-coded SIM_PROD_WS_P_DATAGOVERNANCE
df = spark.read.table(SOURCE_TABLE)
df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(TARGET_TABLE)
print(f"[{vl.ENV_NAME}] {SOURCE_TABLE} -> {TARGET_TABLE} : {df.count()} rows")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
