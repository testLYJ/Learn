import numpy as np

arr = []
while True:
    try:
        a = int(input("Enter a number(输入非数字视为结束): "))
        arr.append(a)
    except ValueError:
        break
b = None
while True:
    try:
        b = int(input("Enter a number: "))
        if b >= 0 and b <= len(arr):
            break
        else:
            print("请输入在0-",len(arr),"之间的数字")
            continue
    except ValueError:
        continue

newarr = []
l = b
while True:
    if b!=0:
        newarr.append(arr[len(arr)-b])
        b-=1
        continue
    for i in range(len(arr)-l-1):
        newarr.append(arr[i])
    if len(arr)-l-1 == 0:
        newarr.append(arr[0])
    break
print(arr)
print(newarr)