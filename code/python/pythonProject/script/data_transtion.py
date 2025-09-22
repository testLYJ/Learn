import pandas as pd

emp = pd.read_csv(
    filepath_or_buffer='emp.csv',
    encoding='utf-8')

dept = pd.read_csv(
    filepath_or_buffer='dept.csv',
    encoding='utf-8')

emp_group = emp.groupby('DepartmentID')
list = []
print(emp_group)
for key,item in emp_group:
    list.append(key)


dept_fifter = dept['DepartmentID'].isin(list)
dept_result = dept[dept_fifter]

print(dept_result)

result_emp = pd.merge(emp, dept_result, how='left', on='DepartmentID')

result_emp.to_csv('result_emp.csv',index=False)


