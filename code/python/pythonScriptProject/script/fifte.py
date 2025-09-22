import pandas as pd

df = pd.read_excel('test/1.xlsx')
# filtered_df = df[df['Sales Net Price'] == 0]
#
# filtered_df.to_excel('Price0.xlsx', index=False)

# filtered_df2 = df[df['Sales Net Price'] != 0]
# filtered_df2 = filtered_df2[filtered_df2['Date'] == '2024/01/04']
# filtered_df2= filtered_df2.groupby('Sales Doc Num')['Sales Quantity'].sum()
filtered_df2= df.groupby('Date')['sales_net_price'].sum()
# filtered_df2= filtered_df2.groupby('Sales Doc Num').size()
filtered_df2.to_excel('bbbbbbbbbbbbbbbbbb.xlsx')