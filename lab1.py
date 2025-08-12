import pandas as pd

"""
Requirements Document
Problem Statement:
- The business wants to identify the top 5 products by revenue. 
- Understand how customer sentiment varies for these products.
Key Metrics:
- Total revenue per product (sum of sale_price)
- Average customer sentiment score per product
Desired Insights:
- List of top 5 products ranked by total revenue
- Average sentiment score for each of these top 5 products
Data Sources:
- sales_data_raw.csv: Contains sales transactions (product_id, sale_price, customer_id)
- customer_feedback.json: Contains customer feedback (customer_id, product_id, sentiment_score)
"""

# LAB1: Data Analysis and Visualization
sales_df = pd.read_csv('raw_data/sale_price.csv')
feedback_df = pd.read_json('raw_data/customer_feedback.json')

print("Sales Data Sample:")
print(sales_df.head())

print("\nCustomer Feedback Sample:")
print(feedback_df.head())

# Keep only required columns
required_sales_cols = ['product_id', 'sale_price', 'customer_id']
required_feedback_cols = ['customer_id', 'product_id', 'sentiment_score']

print("\nSelected Sales Columns:")
print(sales_df[required_sales_cols].head())

print("\nSelected Feedback Columns:")
print(feedback_df[required_feedback_cols].head())

# Calculate total revenue per product
sales_df['revenue'] = sales_df['sale_price']
product_revenue = sales_df.groupby('product_id')['revenue'].sum().reset_index()
top5_products = product_revenue.sort_values(by='revenue', ascending=False).head(5)

print("\nTop 5 Products by Revenue:")
print(top5_products)

# Merge with feedback to analyze sentiment for top products
top5_ids = top5_products['product_id']
top_feedback = feedback_df[feedback_df['product_id'].isin(top5_ids)]
sentiment_by_product = top_feedback.groupby('product_id')['sentiment_score'].mean().reset_index()

print("\nAverage Sentiment Score for Top 5 Products:")
print(sentiment_by_product)
