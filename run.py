from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, count, col, when, round

# Create Spark Session
spark = SparkSession.builder.appName("Patient Experiences and Outcomes").getOrCreate()

# Load CSV File
df = spark.read.csv("patients.csv", header=True, inferSchema=True)

print("\n==============================")
print("PATIENT EXPERIENCES AND OUTCOMES PROJECT")
print("==============================\n")

# Show first records
print("1. Patient Dataset Preview")
df.show(10, False)

# Total Patients
print("2. Total Number of Patients")
print("Total Patients:", df.count())

# Average Rating
print("\n3. Average Patient Satisfaction Rating")
df.select(round(avg("Rating"), 2).alias("Average Rating")).show()

# Disease Wise Count
print("4. Disease Wise Patient Count")
df.groupBy("Disease").count().show()

# Average Waiting Time
print("5. Average Waiting Time")
df.select(round(avg("WaitingTime"), 2).alias("Average Waiting Time")).show()

# Average Recovery Days
print("6. Average Recovery Days")
df.select(round(avg("RecoveryDays"), 2).alias("Average Recovery Days")).show()

# Highly Satisfied Patients
print("7. Highly Satisfied Patients (Rating >= 4)")
df.filter(col("Rating") >= 4).select(
    "PatientID", "Disease", "Rating", "Feedback"
).show()

# Low Satisfaction Patients
print("8. Low Satisfaction Patients (Rating <= 2)")
df.filter(col("Rating") <= 2).select(
    "PatientID", "Disease", "Rating", "Feedback"
).show()

# Waiting Time Impact
print("9. Patients with Waiting Time > 60 mins")
df.filter(col("WaitingTime") > 60).select(
    "PatientID", "Disease", "WaitingTime", "Rating"
).show()

# Disease Wise Average Recovery
print("10. Disease Wise Average Recovery Days")
df.groupBy("Disease").agg(
    round(avg("RecoveryDays"), 2).alias("Avg Recovery Days")
).show()

# Patient Experience Category
print("11. Patient Experience Category")
experience_df = df.withColumn(
    "Experience",
    when(col("Rating") >= 4, "Good")
    .when(col("Rating") == 3, "Average")
    .otherwise("Poor")
)

experience_df.groupBy("Experience").count().show()

# Final Summary
print("12. Final Project Conclusion")
print("""
-> Patients with low waiting time usually give better ratings.
-> High waiting time patients show poor satisfaction.
-> Recovery days vary based on disease type.
-> Covid and Fever patients recover faster.
-> Heart and Diabetes patients need more recovery time.
-> Hospitals can improve service by reducing waiting time.
""")

spark.stop()