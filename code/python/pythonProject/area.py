arr = []
n = None
while True:
    try:
        n = int(input("几个人排队："))
        break
    except ValueError:
        print("输入非数字！！")
        continue
for i in range(n):
    arr.append(i+1)
print(arr)
i = 1
j = 0
k = 0
while len(arr) > 1:
    if i == 3:
        del arr[j]
        i = 0
        j-=1

    if j >= len(arr) - 1:
        j = 0
    else:
        j+=1
    i+=1
print(arr[0])