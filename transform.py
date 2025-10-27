from pyspark.sql.functions import col, to_date, round, trim, initcap, when

def transform_orders(df):
    # Convert order_date to proper date
    df = df.withColumn("order_date", to_date(col("order_date"), "yyyy-MM-dd"))
    
    # Round order_amount
    df = df.withColumn("order_amount", round(col("order_amount"), 2))
    
    # Clean status text
    df = df.withColumn("status", initcap(trim(col("status"))))
    
    # Map order status -> payment mode
    df = df.withColumn(
        "status",
        when(col("status") == "Pending", "Credit Card")
        .when(col("status") == "Cancelled", "COD")
        .when(col("status") == "Shipped", "UPI")
        .when(col("status") == "Delivered", "Debit Card")
        .otherwise("Other")  # fallback
    )
   
    
    # Deduplicate on order_id
    df = df.dropDuplicates(["order_id"])
    
    # Handle nulls
    df = df.fillna({"status": "Unknown", "order_amount": 0.0, "status": "Other"})

     # Rename columns to match SQL Server
    df = (
        df.withColumnRenamed("order_id", "OrderID")
          .withColumnRenamed("customer_id", "CustomerID")
          .withColumnRenamed("order_date", "OrderDate")
          .withColumnRenamed("order_amount", "Amount")
          .withColumnRenamed("status", "OrderStatus")
    )
    
    return df
