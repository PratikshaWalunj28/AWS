from pyspark.sql import SparkSession

# Step 1: Create SparkSession
spark = SparkSession.builder \
    .appName("Simple PySpark Example") \
    .getOrCreate()

# Step 2: Create sample data
data = [("John", 28), ("Sara", 33), ("Mike", 41)]
columns = ["Name", "Age"]

# Step 3: Create DataFrame
df = spark.createDataFrame(data, columns)

# Step 4: Show data
df.show()

# Step 5: Filter example
df.filter(df.Age > 30).show()

# Step 6: Stop Spark
spark.stop()
