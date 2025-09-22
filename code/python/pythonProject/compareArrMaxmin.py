import numpy as np

arr = []
while True:
    try:
        a = int(input("Enter a number(输入非数字视为结束): "))
        arr.append(a)
    except ValueError:
        break

print(arr)
for i in range(len(arr)):
    if arr[i] == max(arr):
        ma = arr[0]
        arr[0] = arr[i]
        arr[i] = ma

    if arr[i] == min(arr):
        mi = arr[len(arr)-1]
        arr[len(arr)-1] = arr[i]
        arr[i] = mi
print(arr)