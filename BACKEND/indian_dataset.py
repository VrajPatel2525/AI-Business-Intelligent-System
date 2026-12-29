import pandas as pd

df = pd.read_csv('data/Indian_Ecommerce_Sales.csv')

df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True) 
# or format='mixed', dayfirst=True  OR  format='%d-%m-%Y'
df['Amount'] = pd.to_numeric(df['Amount'])
df['Profit'] = pd.to_numeric(df['Profit'])
df['Quantity'] = pd.to_numeric(df['Quantity'])


# print("Dataset Loaded Successful..!!")
# print("\nTotal Rows and Columns :",df.shape)

# print("\nTop 10 Records..!!")
# print(df.head(10))

print("Columns :",df.columns)
# print("\nData Types Format :",df.dtypes)


# print("Dataset Shape : ",df.shape)

# print("First 5 Records :")
# print(df.head())

# print("Dateset Infromation :")
# df.info()

# ---------------------------------------------------------------

# print("\nAvailable State :")
# print(df['State'].unique)


# print("\nGujarat Records :")
# print(df[df['State'] == 'Gujarat'].shape[0])

# gujarat_revenue = df[df['State'] == 'Gujarat']['Amount'].sum()
# print("\nGujarat Total Revenue :",gujarat_revenue)


# print("\nSurat Total Records : ",df[df['City'] == 'Surat'].shape[0])
# surat_revenue = df[df['City'] == 'Surat']['Amount'].sum()
# print("\nSurat Total Revenue :",surat_revenue)


# state_revenue = df.groupby('State')['Amount'].sum()
# print("\nState wise Revenue :",state_revenue.max())
# print("High Revenue State :",state_revenue.idxmax())             


# city_revenue = df.groupby('City')['Amount'].sum()
# print("Total Cities wise Revenue :\n",city_revenue.head(5))
# print("Total Cities wise Revenue :\n",city_revenue.nlargest(5))
# print("\nTotal Cities Revenue :",city_revenue.sum())
# print("\nHigh Revenue City :",city_revenue.idxmax())
# print("\nTop City Revenue : ",city_revenue.max())



# category_task = df.groupby('Category')[['Amount', 'Profit']].sum()

# print("\nCategories wise Revenue & Profit :")
# print(category_task)

# print("\nHighest Revenue Category :",category_task['Amount'].idxmax())
# print("Highest Category Value :",category_task['Amount'].max())

# print("\nHighest Profit Category :",category_task['Profit'].idxmax())
# print("Highest Category Profit Value :",category_task['Profit'].max())

# print("\nCategory Wise  Total Revenue:",category_task['Amount'].sum())
# print("\nCategory Wise  Total Profit:",category_task['Profit'].sum())



# sub_category_task = df.groupby('Sub-Category')['Amount'].sum()
# print("\nTop 5 Sub-Category wise Revenue :")
# print(sub_category_task.head(5))

# print("\nHighest 5 Sub-Category wise Revenue :")
# print(sub_category_task.nlargest(5))



# customer_revenue = df.groupby('CustomerName')['Amount'].sum()
# print("\nTop 5 Customers :\n",customer_revenue.nlargest(5))
# print("\nHighest Revenue Customer : ",customer_revenue.idxmax())
# print("\nHighest Customer Revenue :",customer_revenue.max())
# print("\nTotal Customer Revenue :",customer_revenue.sum())
# print("\nTotal Customers :",customer_revenue.count())



# df['Month'] = df['Order Date'].dt.month
# month_revenue = df.groupby('Month')['Amount'].sum()

# print('\nMonthly Revenue :\n',month_revenue)
# print('\nHighest Revenue Month :',month_revenue.idxmax())
# print('\nHighest Monthly Revenue :',month_revenue.max())



# profit_margin = ((df['Profit'].sum() / df['Amount'].sum()) * 100)
# print("\nProfit Margin (%) : ",profit_margin) 

# category_Prof_margin = df.groupby('Category')[['Profit', 'Amount']].sum()
# category_Prof_margin['profit_margin'] = (category_Prof_margin['Profit'] / category_Prof_margin['Amount'] * 100)
# print("\nProfit Margin (%) :\n ",category_Prof_margin['profit_margin'])
# print("\nProfit Margin (%) Value : ",category_Prof_margin['profit_margin'].max())
# print("\nProfit Margin (%) Category : ",category_Prof_margin['profit_margin'].idxmax())



# orders_records = df['Order ID'].nunique()
# print("\nTotal Orders : ",orders_records)

# total_quantity = df['Quantity'].sum()
# print("\nTotal Quantity :",total_quantity)


# avg_order_value = (df['Amount'].sum() / df['Order ID'].nunique())
# print("\nAverage Order Value : ",avg_order_value)

# avg_quantity_per_order = (
#     df['Quantity'].sum() / df['Order ID'].nunique()
# )
# print("\nAverage Quantity per Order : ",avg_quantity_per_order)



# city_order_task = df.groupby('City')['Order ID'].nunique()
# print("\nCity wise Order Count : \n",city_order_task)
# print("\nTop 5 City wise Order Count : \n",city_order_task.head(5))
# print("\nHighest 5 City wise Order Count : \n",city_order_task.nlargest(5))

# surat_order = (df[df['City'] == 'Surat']['Order ID'].nunique())
# print("\nSurat Order Count :",surat_order)



# -----------------Data Cleaning & Validation-------------------------

# print("\nMissing Values Analysis : ")
# print(df.isnull().sum())


# print("Total Duplicate Values : ", df.duplicated().sum())


# print("\nInvalid Quantity Records : ")
# print(df[df['Quantity']<=0].shape[0])


# print("\nInvalid Amount Records : ", (df[df['Amount']<=0].shape[0]))


# print("\nLoss Making Records : ", (df[df['Profit']<0].shape[0]))

# loss_record = df[df['Profit'] < 0]
# print("\nTotal Loss Records : ",loss_record.shape[0])
# print("Total Loss Amount : ",loss_record['Profit'].sum())


# today = pd.Timestamp.today()
# future_orders = df[df['Order Date'] > today]
# print("\nFuture Order Dates : ", future_orders.shape[0])


# print("\nNegative Amount Records :", df[df['Amount'] < 0].shape[0])

# .shape[0] -- count the Total matching records 