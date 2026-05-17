import pandas as pd
import numpy as np

def transform_data(orders, customers, items, products, sellers, translation):
    print("2. Đang thực hiện Tiền xử lý sâu và Transform ...")

    # ==========================================
    # ACTION ITEM 1: Ép kiểu dữ liệu (Data Casting)
    # ==========================================
    time_cols = ['order_purchase_timestamp', 'order_approved_at', 
                 'order_delivered_carrier_date', 'order_delivered_customer_date', 
                 'order_estimated_delivery_date']
    
    for col in time_cols:
        orders[col] = pd.to_datetime(orders[col], errors='coerce')

    # Lọc đơn hàng thành công và loại bỏ dòng thiếu ngày giao hàng (để tính Lead time)
    orders = orders[orders['order_status'] == 'delivered'].copy()
    orders = orders.dropna(subset=['order_delivered_customer_date', 'order_estimated_delivery_date'])


    # ==========================================
    # ACTION ITEM 3: Chuẩn hóa chuỗi (String Standardization)
    # ==========================================
    def clean_text(series):
        # Hàm xử lý: Loại bỏ dấu (unaccent), chuyển chữ thường, xóa khoảng trắng 2 đầu
        return series.str.normalize('NFKD').str.encode('ascii', errors='ignore').str.decode('utf-8').str.lower().str.strip()

    customers['customer_city'] = clean_text(customers['customer_city'])
    sellers['seller_city'] = clean_text(sellers['seller_city'])


    # ==========================================
    # ACTION ITEM 2 & 4: Xử lý Missing Values và Anomalies (Products)
    # ==========================================
    dim_product = pd.merge(products, translation, on='product_category_name', how='left')
    
    # Fill các category thiếu bản dịch bằng chuỗi 'Other'
    dim_product['product_category_name_english'] = dim_product['product_category_name_english'].fillna('Other')

    # Xử lý trọng lượng = 0 hoặc Null: Thay bằng giá trị Trung vị (Median)
    median_weight = dim_product[dim_product['product_weight_g'] > 0]['product_weight_g'].median()
    dim_product['product_weight_g'] = dim_product['product_weight_g'].replace(0, median_weight)
    dim_product['product_weight_g'] = dim_product['product_weight_g'].fillna(median_weight)


    # ==========================================
    # GOM BẢNG VÀ XÂY DỰNG STAR SCHEMA
    # ==========================================
    
    # 1. Tính toán Logic Nghiệp vụ
    orders['Actual_Delivery_Days'] = (orders['order_delivered_customer_date'] - orders['order_purchase_timestamp']).dt.days
    orders['Delay_Days'] = (orders['order_delivered_customer_date'] - orders['order_estimated_delivery_date']).dt.days
    orders['Delivery_Status'] = orders['Delay_Days'].apply(lambda x: 'Late' if x > 0 else 'On Time')

    # 2. Tạo Fact_Orders
    fact_orders = pd.merge(orders, items, on='order_id', how='inner')
    fact_orders['Date_Key'] = pd.to_datetime(fact_orders['order_purchase_timestamp'].dt.date)
    fact_orders = fact_orders[['order_id', 'order_item_id', 'customer_id', 'seller_id', 'product_id', 'Date_Key', 
                               'price', 'freight_value', 'Actual_Delivery_Days', 'Delay_Days', 'Delivery_Status']]

    # 3. Tạo các bảng Dimensions
    dim_product = dim_product[['product_id', 'product_category_name_english', 'product_weight_g', 
                               'product_length_cm', 'product_height_cm', 'product_width_cm']]
                               
    dim_seller = sellers[['seller_id', 'seller_zip_code_prefix', 'seller_city', 'seller_state']]
    dim_customer = customers[['customer_id', 'customer_unique_id', 'customer_city', 'customer_state']]
    
    dim_time = pd.DataFrame({'Date_Key': orders['order_purchase_timestamp'].dt.date}).drop_duplicates()
    dim_time['Date_Key'] = pd.to_datetime(dim_time['Date_Key'])
    dim_time['Year'] = dim_time['Date_Key'].dt.year
    dim_time['Quarter'] = dim_time['Date_Key'].dt.quarter
    dim_time['Month'] = dim_time['Date_Key'].dt.month

    print("-> Tiền xử lý hoàn tất. Sẵn sàng tải vào DW!")
    return fact_orders, dim_customer, dim_seller, dim_product, dim_time