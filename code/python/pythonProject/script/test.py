import pandas as pd


dept = pd.read_csv('dept.csv', encoding='utf-8')
emp = pd.read_csv('emp.csv', encoding='utf-8')

emp_group = emp.groupby('DepartmentID')
print(type(emp_group))
list = []
for key, iteam in emp_group:
    list.append(key)

dept_fifter = dept['DepartmentID'].isin(list)

result = pd.merge(emp, dept[dept_fifter], on='DepartmentID')

result.to_csv('result.csv', encoding='utf-8', index=False)