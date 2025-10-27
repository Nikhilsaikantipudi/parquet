import extract
from transform import transform_orders
from pyspark.sql import SparkSession
from load import connect_to_sql,insert_data

def main():
    # Extract (pandas DataFrame)
    pdf = extract.df 
    sql_engine=connect_to_sql()

    # Create SparkSession
    spark = SparkSession.builder.appName("OrdersETL").getOrCreate()

    # Convert pandas → Spark DataFrame
    df = spark.createDataFrame(pdf)

    # Transform in PySpark  
    transformed_df = transform_orders(df)

    # Show results
    transformed_df.show(5, truncate=False)

    insert_data(sql_engine,transformed_df,'parquet_data')
    print("Data is inserted")

if __name__ == "__main__":
    main()
