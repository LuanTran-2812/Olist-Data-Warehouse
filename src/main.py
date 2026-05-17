from extract import load_raw_data
from transform import transform_data
from load import load_to_sql_server

if __name__ == "__main__":
    print("=== BẮT ĐẦU CHẠY ETL ===")
    
    # Extract
    orders, customers, items, products, sellers, translation = load_raw_data()
    
    # Transform
    fact_orders, dim_customer, dim_seller, dim_product, dim_time = transform_data(
        orders, customers, items, products, sellers, translation
    )
    
    # Load
    load_to_sql_server(fact_orders, dim_customer, dim_seller, dim_product, dim_time)
    
    print("=== HOÀN THÀNH ===")