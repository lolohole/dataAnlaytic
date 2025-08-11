import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_cleaning import load_and_clean

def analyze():
    df = load_and_clean()
    df['year_month'] = df['order_purchase_timestamp'].dt.to_period('M')

    # 1. Total orders per month
    orders_per_month = df.groupby('year_month')['order_id'].nunique()
    orders_per_month.plot(kind='line', figsize=(10,6), marker='o')
    plt.title("Monthly Number of Orders")
    plt.xlabel("Year-Month")
    plt.ylabel("Orders")
    plt.savefig("output/plots/orders_over_time.png")
    plt.close()

    # 2. Revenue by customer state
    revenue_by_state = df.groupby('customer_state')['price'].sum().sort_values(ascending=False).head(10)
    revenue_by_state.plot(kind='bar', figsize=(10,6), color='skyblue')
    plt.title("Top 10 States by Revenue")
    plt.xlabel("State")
    plt.ylabel("Revenue")
    plt.savefig("output/plots/revenue_by_state.png")
    plt.close()

if __name__ == "__main__":
    analyze()
