import psycopg2
import pandas as pd

db = psycopg2.connect(
    host = 'localhost',
    user = 'postgres',
    password = '1234',
    database='test',
    port=5432,)


cursor = db.cursor()
# cursor.execute("insert into company values(3,'那倒是',33,'dda',324)")
cursor.execute('select * from company')
data = cursor.fetchall()
des = cursor.description
print(des)
# for i in range(len(des)):
#     print(des[i][0])
columnName = [des[i][0] for i in range(len(des))]
# print(type(data))
df = pd.DataFrame(data, columns=columnName)
df.to_csv('da.csv')
# print(df)
# db.commit()
db.close()