import pandas as pd

def load_and_clean():
    # مسارات كاملة للملفات
    base_path = r"C:\Users\Roaa Center\OneDrive\سطح المكتب\olist-ecommerce-analysis\data\\"

    # تحميل الملفات
    orders = pd.read_csv(base_path + "olist_orders_dataset.csv")
    customers = pd.read_csv(base_path + "olist_customers_dataset.csv")
    order_items = pd.read_csv(base_path + "olist_order_items_dataset.csv")
    payments = pd.read_csv(base_path + "olist_order_payments_dataset.csv")
    products = pd.read_csv(base_path + "olist_products_dataset.csv")
    sellers = pd.read_csv(base_path + "olist_sellers_dataset.csv")
    reviews = pd.read_csv(base_path + "olist_order_reviews_dataset.csv")
    geolocation = pd.read_csv(base_path + "olist_geolocation_dataset.csv")
    category_translation = pd.read_csv(base_path + "product_category_name_translation.csv")

    # تحويل التاريخ
    orders['order_purchase_timestamp'] = pd.to_datetime(orders['order_purchase_timestamp'])

    # دمج البيانات
    df = orders.merge(customers, on='customer_id', how='left')\
               .merge(order_items, on='order_id', how='left')\
               .merge(products, on='product_id', how='left')\
               .merge(sellers, on='seller_id', how='left')\
               .merge(payments, on='order_id', how='left')\
               .merge(reviews, on='order_id', how='left')\
               .merge(category_translation, on='product_category_name', how='left')

    # حذف الصفوف اللي تفتقد بيانات رئيسية
    df.dropna(subset=['order_purchase_timestamp'], inplace=True)

    return df

if __name__ == "__main__":
    df = load_and_clean()
    print("✅ Data Loaded. Shape:", df.shape)
    print(df[['order_id', 'order_purchase_timestamp', 'product_category_name_english']].head())
