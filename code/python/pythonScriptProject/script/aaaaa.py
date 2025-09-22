import pandas as pd

df = pd.read_excel('test/11111.xlsx')
# filtered_df = df[df['Sales Net Price'] == 0]
#
# filtered_df.to_excel('Price0.xlsx', index=False)

# filtered_df2 = df[df['Sales Net Price'] != 0]
# filtered_df2 = df[df['Date'] == 20240104]
# filtered_df2= df.groupby('Material Num')['Sales Net Price'].sum()
# filtered_df2= filtered_df2.groupby('Sales_Doc_Num').size()
filtered_df2= df.groupby('Date')['Sales Net Price'].sum()
# filtered_df2= df.groupby('accounting doc num')['sales net price'].sum()
filtered_df2.to_excel('aaaaaaaaaaaaaa.xlsx')
# df_a = pd.read_excel('test/22222.xlsx').groupby('Sales_Doc_Num')['Sales_Net_Price'].sum()
#
# df_a.to_excel('df_a.xlsx')