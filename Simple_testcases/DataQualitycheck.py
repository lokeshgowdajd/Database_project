import os
import sqlite3

# =====================================================
# Set Environment Variables (BEFORE importing pydeequ)
# =====================================================

os.environ["SPARK_VERSION"] = "3.5"
os.environ["HADOOP_HOME"] = r"C:\hadoop"
os.environ["PATH"] = os.environ["HADOOP_HOME"] + r"\bin;" + os.environ["PATH"]

from pyspark.sql import SparkSession
from pyspark.sql.types import (
    StructType,
    StructField,
    LongType,
    StringType,
    IntegerType
)

import pydeequ
from pydeequ.checks import Check, CheckLevel
from pydeequ.verification import VerificationSuite, VerificationResult

# =====================================================
# Database Path
# =====================================================

db_path = r"C:\Users\lokesh gowda.LAPTOP-JLPKIQ6N\Documents\Database_project\scenario1\students.db"

# =====================================================
# Create Spark Session
# =====================================================

spark = (
    SparkSession.builder
    .master("local[*]")
    .appName("SQLite Data Quality Check")
    .config("spark.jars.packages", pydeequ.deequ_maven_coord)
    .config("spark.jars.excludes", pydeequ.f2j_maven_coord)
    .config("spark.driver.memory", "2g")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

# =====================================================
# Connect SQLite
# =====================================================

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# =====================================================
# Read StudentDetails
# =====================================================

cursor.execute("""
SELECT
id,
name,
location,
email,
join_Date
FROM StudentDetails
""")

student_rows = cursor.fetchall()

student_schema = StructType([
    StructField("id", LongType(), True),
    StructField("name", StringType(), True),
    StructField("location", StringType(), True),
    StructField("email", StringType(), True),
    StructField("join_Date", StringType(), True)
])

student_df = spark.createDataFrame(
    student_rows,
    schema=student_schema
)

print("="*60)
print("StudentDetails")
print("="*60)

student_df.printSchema()
student_df.show(truncate=False)

# =====================================================
# Read StudentScores
# =====================================================

cursor.execute("""
SELECT
id,
subject,
marks
FROM StudentScores
""")

score_rows = cursor.fetchall()

score_schema = StructType([
    StructField("id", LongType(), True),
    StructField("subject", StringType(), True),
    StructField("marks", IntegerType(), True)
])

scores_df = spark.createDataFrame(
    score_rows,
    schema=score_schema
)

print("="*60)
print("StudentScores")
print("="*60)

scores_df.printSchema()
scores_df.show(truncate=False)

# =====================================================
# StudentDetails Checks
# =====================================================

student_check = (
    Check(spark, CheckLevel.Error, "StudentDetails Validation")
    .isComplete("id")
    .isUnique("id")
    .isComplete("name")
    .isComplete("location")
    .isComplete("email")
    .containsEmail("email")
    .isComplete("join_Date")
)

student_result = (
    VerificationSuite(spark)
    .onData(student_df)
    .addCheck(student_check)
    .run()
)

student_result_df = VerificationResult.checkResultsAsDataFrame(
    spark,
    student_result
)

print("="*60)
print("StudentDetails Validation")
print("="*60)

student_result_df.show(truncate=False)

# =====================================================
# StudentScores Checks
# =====================================================

score_check = (
    Check(spark, CheckLevel.Error, "StudentScores Validation")
    .isComplete("id")
    .isComplete("subject")
    .isComplete("marks")
    .isNonNegative("marks")
    .isLessThanOrEqualTo("marks", 100)
)

score_result = (
    VerificationSuite(spark)
    .onData(scores_df)
    .addCheck(score_check)
    .run()
)

score_result_df = VerificationResult.checkResultsAsDataFrame(
    spark,
    score_result
)

print("="*60)
print("StudentScores Validation")
print("="*60)

score_result_df.show(truncate=False)

# =====================================================
# Foreign Key Check
# =====================================================

print("="*60)
print("Foreign Key Validation")
print("="*60)

invalid_ids = scores_df.join(
    student_df,
    on="id",
    how="left_anti"
)

if invalid_ids.count() == 0:
    print("✓ All Student IDs exist.")
else:
    print("Invalid IDs Found")
    invalid_ids.show()

# =====================================================
# Cleanup
# =====================================================

conn.close()
spark.stop()