import pandas as pd

def load_raw_data():
    print("1. Đang đọc dữ liệu từ thư mục data/raw...")
    raw_path = "data/raw"
    
    orders = pd.read_csv(f"{raw_path}/olist_orders_dataset.csv")
    customers = pd.read_csv(f"{raw_path}/olist_customers_dataset.csv")
    items = pd.read_csv(f"{raw_path}/olist_order_items_dataset.csv")
    products = pd.read_csv(f"{raw_path}/olist_products_dataset.csv")
    sellers = pd.read_csv(f"{raw_path}/olist_sellers_dataset.csv")
    translation = pd.read_csv(f"{raw_path}/product_category_name_translation.csv")
    
    print("-> Đọc dữ liệu hoàn tất!")
    return orders, customers, items, products, sellers, translation