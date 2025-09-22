import pandas as pd

mydataset = {
    'name':[1,1,2,2,3,3,4],
    'bug_statu':[0,1,1,0,0,1,1],
    'sex':[0,1,0,1,0,1,0]
}
myvar = pd.DataFrame(mydataset)
myvar.sort_values(by = 'name',inplace=True)
print(myvar)
df = myvar.groupby('name')['bug_statu'].last()
print(df)
last_sta = df.reset_index(name='bug_status_last')
next_sta = df.shift(-1).reset_index(name='bug_status_next')
print(next_sta)
# print(df3)
myvar = pd.merge(myvar,last_sta,on='name',how='left')
myvar = myvar.merge(next_sta,on='name',how='left')
print(myvar)
print("============")
myvar['bug_status_next'] = myvar['bug_status_next'].fillna(myvar['bug_status_last'])
# print(df3)
# print("==========")
# print(myvar)
# print(df2)
print(myvar)