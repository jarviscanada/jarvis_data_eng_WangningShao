# Databricks notebook source
# MAGIC %md
# MAGIC # ETL `bookings.csv` file

# COMMAND ----------

from pyspark.sql.types import StructType, StructField, IntegerType, TimestampType

file_location = "/Volumes/fundamentals/default/spark/bookings.csv"

#first row of this csv file is a header, so we set header to true
df = spark.read.format("csv").option("header", "true").option("inferSchema", "true").load(file_location)
df.printSchema()

# Define schema manually for the bookings table
schema = StructType([
    StructField("bookid", IntegerType(), True),
    StructField("facid", IntegerType(), True),
    StructField("memid", IntegerType(), True),
    StructField("starttime", TimestampType(), True),
    StructField("slots", IntegerType(), True)
])

# Read data from CSV file into DataFrame with predefined schema
df = spark.read.format("csv").option("header", "true").schema(schema).load(file_location)

# Create the bronze schema if it doesn't exist yet
spark.sql("CREATE SCHEMA IF NOT EXISTS fundamentals.bronze")

# Drop the table if it already exists
spark.sql("DROP TABLE IF EXISTS fundamentals.bronze.bookings")

# Write data from DataFrame into managed table
df.write.saveAsTable("fundamentals.bronze.bookings")


# COMMAND ----------

# MAGIC %md
# MAGIC # ETL `facilities.csv` file

# COMMAND ----------

from pyspark.sql.types import StringType, DecimalType
# Write a ETL job for `facilities.csv`
file_location = "/Volumes/fundamentals/default/spark/facilities.csv"

schema = StructType([
    StructField("facid", IntegerType(), True),
    StructField("name", StringType(), True),
    StructField("membercost", DecimalType(10, 2), True),
    StructField("guestcost", DecimalType(10, 2), True),
    StructField("initialoutlay", DecimalType(10, 2), True),
    StructField("monthlymaintenance", DecimalType(10, 2), True)
])

# Read data from CSV file into DataFrame with predefined schema
df = spark.read.format("csv").option("header", "true").schema(schema).load(file_location)

# Create the bronze schema if it doesn't exist yet
spark.sql("CREATE SCHEMA IF NOT EXISTS fundamentals.bronze")

# Drop the table if it already exists
spark.sql("DROP TABLE IF EXISTS fundamentals.bronze.facilities")

# Write data from DataFrame into managed table
df.write.saveAsTable("fundamentals.bronze.facilities")


# COMMAND ----------

# MAGIC %md
# MAGIC # ETL `members.csv` file

# COMMAND ----------

# Write a ETL job Complete ETL for `members.csv`
file_location = "/Volumes/fundamentals/default/spark/members.csv"

schema = StructType([
    StructField("memid", IntegerType(), True),
    StructField("surname", StringType(), True),
    StructField("firstname", StringType(), True),
    StructField("address", StringType(), True),
    StructField("zipcode", IntegerType(), True),
    StructField("telephone", StringType(), True),
    StructField("recommendedby", IntegerType(), True),
    StructField("joindate", TimestampType(), True)
])

# Read data from CSV file into DataFrame with predefined schema
df = spark.read.format("csv").option("header", "true").schema(schema).load(file_location)

# Create the bronze schema if it doesn't exist yet
spark.sql("CREATE SCHEMA IF NOT EXISTS fundamentals.bronze")

# Drop the table if it already exists
spark.sql("DROP TABLE IF EXISTS fundamentals.bronze.memebers")

# Write data from DataFrame into managed table
df.write.saveAsTable("fundamentals.bronze.members")
