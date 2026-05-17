# Olist Data Warehouse

Dự án xây dựng Kho dữ liệu (Data Warehouse) và tự động hóa quy trình ETL (Extract - Transform - Load) phân tích tập dữ liệu thương mại điện tử Olist.

## 📂 Cấu trúc dự án

Dự án được tổ chức theo cấu trúc chuẩn dành cho các bài toán Data Pipeline:

```text
OLIST-DATA-WAREHOUSE/
│
├── dashboards/               # Chứa các file báo cáo, trực quan hóa dữ liệu
│   └── Logistics_Dashboard.pbix  # Dashboard Power BI phân tích Logistics
│
├── data/
│   └── raw/                  # Chứa dữ liệu thô gốc tải về từ nguồn
│       ├── olist_customers_dataset.csv
│       ├── olist_orders_dataset.csv
│       ├── olist_products_dataset.csv
│       └── ...               # (Lưu ý: Thư mục này được ignore trên GitHub để tối ưu dung lượng)
│
├── notebooks/                # Chứa các file Jupyter Notebook (phục vụ nghiên cứu, thử nghiệm)
│   └── eda.ipynb             # Notebook phân tích khám phá dữ liệu (Exploratory Data Analysis)
│
├── src/                      # Mã nguồn chính của quy trình ETL
│   ├── extract.py            # Module trích xuất dữ liệu (Extract)
│   ├── transform.py          # Module làm sạch và biến đổi dữ liệu (Transform)
│   ├── load.py               # Module tải dữ liệu vào kho (Load)
│   └── main.py               # File thực thi chính để chạy toàn bộ pipeline
│
├── venv/                     # Môi trường ảo Python (Được ignore trên GitHub)
├── .gitignore                # Quản lý các tệp không đẩy lên kho lưu trữ
└── requirements.txt          # Danh sách các thư viện Python (dependencies) cần thiết