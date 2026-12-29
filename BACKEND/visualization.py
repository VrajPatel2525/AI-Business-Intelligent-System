import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/Indian_Ecommerce_Sales.csv')


# print("\nTop 5 Indian E-Commerce Sales Data :")
# print(df.head())

# print('\nDataset Information : ')
# print(df.info())

print("\nColumns :",df.columns)


# ---------------------------CATEGORY_REVENUE ( BAR CHART )--------------------------------

# category_revenue = df.groupby('Category')['Amount'].sum()

# print("\nCategory wise Revenue :")
# print(category_revenue)


# plt.bar(category_revenue.index, category_revenue.values)
# plt.title("Category wise Revenue Analysis..!!")
# plt.xlabel("Category")
# plt.ylabel("Total Revenue")

# plt.show()

# ---------------------------MONTHLY_REVENUE ( LINE CHART )---------------------------

# df['Order Date'] = pd.to_datetime(df["Order Date"], dayfirst=True)

# # df['Month'] = df['Order Date'].dt.to_period('M').astype(str)
# # monthly_revenue = df.groupby('Month')['Amount'].sum()
# monthly_revenue = df.groupby(df['Order Date'].dt.to_period('M'))['Amount'].sum()

# print("\nMonthly_Revenue :")
# print(monthly_revenue)

# plt.figure(figsize=(10,5))

# plt.plot(
#     monthly_revenue.index,
#     monthly_revenue.values,
#     marker='o'
# )

# plt.title('Month Revenue Trend..!!')
# plt.xlabel('Months')
# plt.ylabel('Total Revenue')

# plt.xticks(rotation=40)
# plt.grid(True)

# plt.tight_layout()
# plt.show()


# ---------------------------CATEGORY_PROFIT ( BAR CHART )---------------------------

category_profit = df.groupby('Category')['Profit'].sum()

print("\nCategory wise Profit :")
print(category_profit)

print("\nHighest Profit : ")
print(category_profit.max())

print("\nHighest profit Category : ")
print(category_profit.idxmax())

# plt.figure(figsize=(10,6))

# plt.bar(category_profit.index, category_profit.values)

# plt.title("Category wise Profit Analysis..!!")
# plt.xlabel("Category")
# plt.ylabel("Total Profit")

# plt.show()

# ---------------------------CITIES_REVENUE ( LINE CHART )---------------------------

# city_revenue = df.groupby('City')['Amount'].sum()

# top_5_cities = city_revenue.nlargest(5)

# print("\nTop 5 Cities By Revenue :",)
# print(top_5_cities)

# plt.figure(figsize=(10,5))

# plt.bar(
#     top_5_cities.index,
#     top_5_cities.values,
# )

# plt.title('Top 5 Cities Revenue Trend..!!')
# plt.xlabel('Cities')
# plt.ylabel('Total Revenue')

# plt.xticks(rotation=30)
# plt.tight_layout()
# plt.show()

# ---------------------------CUSTOMERS_REVENUE ( BAR CHART )---------------------------

# customer_revenue = df.groupby('CustomerName')['Amount'].sum()

# top_5_customers = customer_revenue.nlargest(5)

# print("\nTop 5 Customers By Revenue :",)
# print(top_5_customers)

# plt.figure(figsize=(10,5))

# plt.bar(
#     top_5_customers.index,
#     top_5_customers.values,
# )

# plt.title('Top 5 Customers Revenue ..!!')
# plt.xlabel('Customers')
# plt.ylabel('Total Revenue')

# plt.xticks(rotation=30)
# plt.tight_layout()
# plt.show()

# ---------------------------KPI METRICS---------------------------

total_customers = df['CustomerName'].nunique()
total_revenue = df['Amount'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order ID'].nunique()
total_quantity = df['Quantity'].sum()

profit_margin = (total_profit/total_revenue) * 100

print("\n========================== BUSINESS KPI METRICS =============================")

print("\nTotal Customers :",total_customers)
print("\nTotal Revenue :",total_revenue)
print("\nTotal Profit :",total_profit)
print("\nTotal Orders :",total_orders)
print("\nTotal Quantity :",total_quantity)
print("\nProfit Margin :",profit_margin)