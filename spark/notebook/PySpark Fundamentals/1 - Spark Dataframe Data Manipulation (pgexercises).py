# Databricks notebook source
# MAGIC %md
# MAGIC # Produce a list of the start times for bookings by members named 'David Farrell'

# COMMAND ----------

df = spark.sql("""
               SELECT starttime FROM fundamentals.bronze.bookings b
               JOIN fundamentals.bronze.members m
               ON b.memid = m.memid
               WHERE m.firstname = 'David' AND m.surname = 'Farrell'               
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Work out the start times of bookings for tennis courts

# COMMAND ----------

df = spark.sql("""
                SELECT b.starttime AS time, f.name
                FROM fundamentals.bronze.bookings b
                JOIN fundamentals.bronze.facilities f
                ON b.facid = f.facid
                WHERE DATE(b.starttime) = '2012-09-21' AND (f.facid = 0 OR f.facid = 1)
                ORDER BY time
                """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Produce a list of all members, along with their recommender in alphabetical order

# COMMAND ----------

df = spark.sql("""
                SELECT m.firstname AS memfname, m.surname AS memsname, m2.firstname AS recfname, m2.surname AS refsname
                FROM fundamentals.bronze.members m
                LEFT JOIN fundamentals.bronze.members m2
                ON m2.memid = m.recommendedby
                ORDER BY m.surname, m.firstname
                """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Produce a list of all members who have used a tennis court

# COMMAND ----------

df = spark.sql("""
               SELECT DISTINCT CONCAT(m.firstname, ' ', m.surname) AS member, f.name AS facility
               FROM fundamentals.bronze.bookings b
               JOIN fundamentals.bronze.members m
               ON b.memid = m.memid
               JOIN fundamentals.bronze.facilities f
               ON b.facid = f.facid
               WHERE b.facid = 0 OR b.facid = 1
               ORDER BY member, facility
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Produce a list of all members, along with their recommender, using no joins.

# COMMAND ----------

df = spark.sql("""
               SELECT DISTINCT CONCAT(m.firstname, ' ', m.surname) AS member,
               (
                    SELECT MAX(CONCAT(m2.firstname, ' ', m2.surname))
                    FROM fundamentals.bronze.members m2
                    WHERE m2.memid = m.recommendedby
               ) AS recommender
               FROM fundamentals.bronze.members m
               ORDER BY member, recommender
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Count the number of recommendations each member makes.

# COMMAND ----------

df = spark.sql("""
               SELECT recommendedBy, COUNT(*) AS count
               FROM fundamentals.bronze.members
               WHERE recommendedBy IS NOT NULL
               GROUP BY recommendedBy
               ORDER BY recommendedBy
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # List the total slots booked per facility

# COMMAND ----------

df = spark.sql("""
               SELECT facid, SUM(slots) AS total
               FROM fundamentals.bronze.bookings
               GROUP BY facid
               ORDER BY facid
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # List the total slots booked per facility in a given month

# COMMAND ----------

df = spark.sql("""
               SELECT facid, SUM(slots) AS total
               FROM fundamentals.bronze.bookings
               WHERE month(starttime) = 9 AND year(starttime) = 2012
               GROUP BY facid
               ORDER BY total
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # List the total slots booked per facility per month

# COMMAND ----------

df = spark.sql("""
               SELECT facid, month(starttime) as month, SUM(slots) AS total
               FROM fundamentals.bronze.bookings
               WHERE year(starttime) = 2012
               GROUP BY facid, month(starttime)
               ORDER BY facid, month
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Find the count of members who have made at least one booking

# COMMAND ----------

df = spark.sql("""
               SELECT COUNT(DISTINCT memid)
               FROM fundamentals.bronze.bookings
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # List each member's first booking after September 1st 2012

# COMMAND ----------

df = spark.sql("""
               SELECT surname, firstname, m.memid, MIN(starttime)
               FROM fundamentals.bronze.bookings b
               JOIN fundamentals.bronze.members m
               ON b.memid = m.memid
               WHERE starttime >= TIMESTAMP '2012-09-01 00:00:00'
               GROUP BY m.surname, m.firstname, m.memid
               ORDER BY m.memid
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Format the names of members

# COMMAND ----------

df = spark.sql("""
               SELECT CONCAT(surname, ',', firstname) AS name
               FROM fundamentals.bronze.members
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Perform a case-insensitive search

# COMMAND ----------

df = spark.sql("""
               SELECT * FROM fundamentals.bronze.facilities
               WHERE name ILIKE 'tennis%'
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Find telephone numbers with parentheses

# COMMAND ----------

df = spark.sql("""
               SELECT memid, telephone
               FROM fundamentals.bronze.members
               WHERE telephone LIKE '%(%)%'
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Count the number of members whose surname starts with each letter of the alphabet

# COMMAND ----------

df = spark.sql("""
               SELECT SUBSTR(surname, 1, 1) AS letter, COUNT(*) AS count
               FROM fundamentals.bronze.members
               GROUP BY letter
               ORDER BY letter
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Generate a list of all the dates in September 2012

# COMMAND ----------

df = spark.sql("""
               SELECT DATE_FORMAT(starttime, 'yyyy-MM-dd HH:mm:ss') AS ts
               FROM fundamentals.bronze.bookings
               WHERE MONTH(DATE(starttime)) = 9 AND YEAR(DATE(starttime)) = 2012
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC # Return a count of bookings for each month

# COMMAND ----------

df = spark.sql("""
               SELECT DATE_FORMAT(DATE_TRUNC('month', starttime), 'yyyy-MM-dd HH:mm:ss') as month, COUNT(*) AS count
               FROM fundamentals.bronze.bookings
               GROUP BY month
               ORDER BY month
               """)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC