import pandas as pd
from sqlalchemy import create_engine
import urllib

def load_to_sql_server(fact_orders, dim_customer, dim_seller, dim_product, dim_time):
    print("3. Đang đẩy dữ liệu vào SQL Server...")
    
    server = 'DESKTOP-9GV1CNV\\SQLEXPRESS' 
    database = 'Olist_DW'
    
    params = urllib.parse.quote_plus(
        f'DRIVER={{ODBC Driver 17 for SQL Server}};'
        f'SERVER={server};'
        f'DATABASE={database};'
        f'Trusted_Connection=yes;'
    )
    
    # fast_executemany=True giúp tăng tốc độ insert vào SQL Server cực kỳ mạnh mẽ
    engine = create_engine(f'mssql+pyodbc:///?odbc_connect={params}', fast_executemany=True)
    
    # chunksize=10000 để chia nhỏ dữ liệu, tránh lỗi tràn RAM (Memory Error)
    print("-> Đang nạp Dim_Customer...")
    dim_customer.to_sql('Dim_Customer', con=engine, if_exists='replace', index=False, chunksize=10000)
    
    print("-> Đang nạp Dim_Seller...")
    dim_seller.to_sql('Dim_Seller', con=engine, if_exists='replace', index=False, chunksize=10000)
    
    print("-> Đang nạp Dim_Product...")
    dim_product.to_sql('Dim_Product', con=engine, if_exists='replace', index=False, chunksize=10000)
    
    print("-> Đang nạp Dim_Time...")
    dim_time.to_sql('Dim_Time', con=engine, if_exists='replace', index=False, chunksize=10000)
    
    print("-> Đang nạp Fact_Orders...")
    fact_orders.to_sql('Fact_Orders', con=engine, if_exists='replace', index=False, chunksize=10000)
    
    print("-> HOÀN TẤT! Dữ liệu đã vào Kho an toàn.")