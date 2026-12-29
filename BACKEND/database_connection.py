import pymysql
import pandas as pd

from dotenv import load_dotenv
import os

load_dotenv()


connection = pymysql.connect(
    host=os.getenv('DB_HOST'),
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD'),
    database=os.getenv('DB_NAME')
)


# print("MySQL Database connected successfully..!!")

# cursor = connection.cursor()
# cursor.execute("select * from Customers")
# result = cursor.fetchall()
# df = pd.DataFrame(result, columns=['customer_ID', 'customer_Name', 'city', 'email'])
# print(df)
# for row in result:
#     print(row)

# print("Customer data:", result)
# connection.close()


cursor = connection.cursor()
cursor.execute(""" select 
   Customers.customer_Name,
   Products.product_Name,
   Products.category,
   Orders.order_Date,
   Sales.quantity,
   Sales.Unit_Price,
   Products.cost_price,
   (Sales.quantity * Sales.Unit_Price) as Revenue 

       from Sales
       inner join Orders on Sales.order_ID = Orders.order_ID
       inner join Customers on Orders.customer_ID = Customers.customer_ID
       inner join Products on Sales.product_ID = Products.product_ID """)

result = cursor.fetchall()
df = pd.DataFrame(result, columns=['customer_Name', 'product_Name', 'category', 'order_Date', 'quantity', 'Unit_Price', 'cost_price', 'Revenue'])

df['order_Date'] = pd.to_datetime(df['order_Date'])   
df['Unit_Price'] = pd.to_numeric(df['Unit_Price'])
df['cost_price'] = pd.to_numeric(df['cost_price'])
df['Revenue'] = pd.to_numeric(df['Revenue'])  
# print(df.dtypes)


# print("Dataframe:\n", df)


# total_revenue = df['Revenue'].sum()
# print("Total Business Revenue: ", total_revenue)


# product_revenue = df.groupby('product_Name')['Revenue'].sum()
# print("\nProduct wise Revenue :\n", product_revenue)

# highest_product = product_revenue.idxmax()
# print("\nHighest Revenue Product : ", highest_product)
# highest_revenue = product_revenue.max()
# print("Highest Revenue :", highest_revenue)



# customer_revenue = df.groupby('customer_Name')['Revenue'].sum()
# print("\nCustomer Name : ", customer_revenue.idxmax())
# print("Highest Revenue : ", customer_revenue.max())


# customer_revenue = df.groupby('customer_Name')['Revenue'].sum().nlargest(5)
# print("\nCustomer Name : ", customer_revenue.index.tolist())
# print("Highest Revenue : ", customer_revenue.values.tolist())
#            OR
# customer_revenue = df.groupby('customer_Name')['Revenue'].sum().sort_values(ascending=False).head(5)
# print("\nTop 5 Customers:\n", customer_revenue)
# print("\nCustomer Name : ", customer_revenue.idxmax())
# print("Highest Revenue : ", customer_revenue.max())



# Top_Date_Revenue = df.groupby('order_Date')['Revenue'].sum()
# print('Highest Revenue Date : ',Top_Date_Revenue.idxmax())
# print('Highest Daily Revenue :',Top_Date_Revenue.max())



# df['Month'] = df['order_Date'].dt.month
# Month_Revenue = df.groupby('Month')['Revenue'].sum()

# print('Monthly Revenue :\n',Month_Revenue)
# print('Highest Revenue Month :',Month_Revenue.idxmax())
# print('Highest Monthly Revenue :',Month_Revenue.max())



df['Profit'] = (df['Unit_Price'] - df['cost_price']) * df['quantity']
# print("Profit Analysis:\n", df[['product_Name', 'quantity', 'Profit']])
# print("\nTotal Business Profit :",df['Profit'].sum())

# product_profit = df.groupby('product_Name')['Profit'].sum()
# print('\nHighest Profit Product :',product_profit.idxmax())
# print('Highest Product Profit :',product_profit.max())



# profit_margin = ((df['Profit'].sum() / df['Revenue'].sum()) * 100)
# print('Profit Margin(%) :', profit_margin)


# product_analysis = df.groupby('product_Name')[['Revenue', 'Profit']].sum()
# product_analysis['profit_margin'] = (product_analysis['Profit']/product_analysis['Revenue']) * 100
# print(product_analysis)
# print('\nHigh Margin Product :', product_analysis['profit_margin'].idxmax())
# print('Product Profit Margin :', product_analysis['profit_margin'].max())



# category_analysis = df.groupby('category')['Profit'].sum()
# print('Highest Product Category :',category_analysis.idxmax())
# print('Highest Category Profit :',category_analysis.max())

# category_analysis = df.groupby('category')[['Revenue','Profit']].sum()
# print(category_analysis)
# print('\nHighest Product Category :',category_analysis['Profit'].idxmax())
# print('Highest Category Profit :',category_analysis['Profit'].max())




#------------------DATA CLEANING----------------------

# print('Missing Values :')
# print(df.isnull().sum())


#------------------DUPLICATE CHECK----------------------

# print('\nDuplicate Records :',df.duplicated().sum())


#------------------DATA (Quantity) VALIDATION----------------------

# print('\nInvalid Quantity Records Validation :')
# print(df[df['quantity']<=0])


#------------------DATA (Price) VALIDATION----------------------

# print('\nInvalid Unit & Cost Price Records Validation :')
# print(df[(df['cost_price']<=0) | (df['Unit_Price']<=0)])


#------------------DATA (Revenue) VALIDATION----------------------


# df['Calculated_Revenue'] = df['quantity'] * df['Unit_Price']

# print('\nRevenue Validation :')
# print(df[df['Revenue'] != df['Calculated_Revenue']])


#------------------DATA (Profit) VALIDATION----------------------

# df['Calculated_Profit'] = (df['Unit_Price'] - df['cost_price']) * df['quantity']

# print('\nProfit Validation :')
# print(df[df['Profit'] != df['Calculated_Profit']])


#------------------DATA (Date Time) VALIDATION----------------------

from datetime import datetime

today = pd.Timestamp.today().normalize()

print('\nFuture Order Dates :')
print(df[df['order_Date'] > today])


# New concepts:

# datetime → Python ka date/time module.
# pd.Timestamp.today() → Current date aur time deta hai.
# .normalize() → Time remove karke sirf date rakhta hai.
# > → Greater than; future dates find karega.

# ------------------------------------------------------------------------

connection.close()

