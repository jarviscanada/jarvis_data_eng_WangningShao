# Databricks notebook source
# MAGIC %md
# MAGIC # ETL Job One: Parquet file
# MAGIC List the total slots booked per facility in a given month and load result into parquet format

# COMMAND ----------

from pyspark.sql import functions as F

df = (
    spark.table("fundamentals.bronze.bookings")
    .filter((F.month("starttime") == 9) & (F.year("starttime") == 2012))
    .groupBy("facid")
    .agg(F.sum("slots").alias("total"))
    .orderBy("total")
)

display(df)

df.write.mode("overwrite").parquet("/Volumes/fundamentals/default/spark/facilitytotal201209.parquet")

# COMMAND ----------

# MAGIC %md
# MAGIC ## ETL Job Two: Partitions
# MAGIC Produce a list of all members who have used a tennis court. Partition the result data by facility column and then save to `threejoin_delta` managed table.

# COMMAND ----------

bookings = spark.table("fundamentals.bronze.bookings").alias('b')
facilities = spark.table("fundamentals.bronze.facilities").alias('f')
members = spark.table("fundamentals.bronze.members").alias('m')

df = (
    bookings
    .join(members, on = 'memid')
    .join(facilities, on = 'facid')
    .filter(F.col('b.facid').isin(0,1))
    .select(
        F.concat(F.col('m.firstname'), F.lit(' '), F.col('m.surname')).alias('member'),
        F.col('f.name').alias('facility')
    )
    .distinct()
    .orderBy("member", "facility")
)
display(df)

(
    df.write
    .format("delta")
    .mode("overwrite")
    .partitionBy("facility")
    .saveAsTable("fundamentals.gold.threejoin_delta")
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## ETL Job Three: HTTP Requests
# MAGIC Extract daily stock price data price from the following companies, Google, Apple, Microsoft, and Tesla. Using following data source
# MAGIC - API: https://rapidapi.com/alphavantage/api/alpha-vantage
# MAGIC - Endpoint: GET `TIME_SERIES_DAILY`
# MAGIC
# MAGIC Find **weekly** max closing price for each company. Then partition `DF` by company and load the DF in to a managed table called, `max_closing_price_weekly`

# COMMAND ----------

import requests

from pyspark.sql import functions as F
from pyspark.sql.types import StructType, StructField, StringType, DoubleType

url = "https://alpha-vantage.p.rapidapi.com/query"
api_key = dbutils.secrets.get(scope="alpha-vantage", key="x-rapidapi-key").strip()
headers = {
    "X-RapidAPI-Host": "alpha-vantage.p.rapidapi.com",
    "X-RapidAPI-Key": api_key
}
companies = {
    "Google": "GOOGL",
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "Tesla": "TSLA"
}
schema = StructType([
    StructField("company", StringType(), True),
    StructField("date", StringType(), True),
    StructField("close", DoubleType(), True)
])

#EXTRACT: Loop through companies and union into one Spark DataFrame
combined_df = spark.createDataFrame([], schema)

for company, symbol in companies.items():
    querystring = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "datatype": "json",
        "outputsize": "compact"
    }
    response = requests.get(url, headers=headers, params=querystring)
    data = response.json()
    if "Time Series (Daily)" not in data:
        print(f"Error fetching {company} ({symbol}):", data)
        continue
    time_series = data["Time Series (Daily)"]
    rows = [
        (company, date_str, float(values["4. close"]))
        for date_str, values in time_series.items()
    ]
    company_df = spark.createDataFrame(rows, schema)
    combined_df = combined_df.union(company_df)

#TRANSFORM: Create week column and calculate weekly max closing price
weekly_max_df = (
    combined_df
    .withColumn("date", F.to_date("date"))
    .withColumn("week", F.date_trunc("week", F.col("date")).cast("date"))
    .groupBy("company", "week")
    .agg(F.max("close").alias("max_closing_price"))
    .orderBy("company", "week")
)
display(weekly_max_df)

#LOAD: Partition by company and save as managed Delta table
(
    weekly_max_df.write
    .format("delta")
    .mode("overwrite")
    .partitionBy("company")
    .saveAsTable("fundamentals.gold.max_closing_price_weekly")
)

# COMMAND ----------

# MAGIC %md
# MAGIC # ETL Job Four: RDBMS
# MAGIC Extract RNA data from a public PostgreSQL database.
# MAGIC - https://rnacentral.org/help/public-database
# MAGIC - Extract 100 RNA records from the `rna` table (hint: use `limit` in your sql)
# MAGIC - hint: use `spark.read.jdbc` https://docs.databricks.com/external-data/jdbc.html
# MAGIC
# MAGIC Load the DF in to a managed table called, `rna_100_records`

# COMMAND ----------

jdbc_url = "jdbc:postgresql://hh-pgsql-public.ebi.ac.uk:5432/pfmegrnargs"
username = "reader"
password = "NWDMCE5xdipIjRrp"

rna = (spark.read
  .format("jdbc")
  .option("url", jdbc_url)
  .option("query", "SELECT * FROM rna LIMIT 100")
  .option("user", username)
  .option("password", password)
  .load()
)
display(rna)

(
    rna.write
    .format("delta")
    .mode("overwrite")
    .saveAsTable("fundamentals.gold.rna_100_records")
)