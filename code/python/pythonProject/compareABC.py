
arr = []
a=b=c=None
while len(arr) < 3:
    if a is None:
        try:
            a = int(input("请输入第一个数a："))
            arr.append(a)
        except ValueError:
            a=None
            print("请输入数字！！！")
            continue

    if b is None:
        try:
            b = int(input("请输入第二个数b："))
            arr.append(b)
        except ValueError:
            b = None
            print("请输入数字！！！")
            continue
    if c is None:
        try:
            c = int(input("请输入第三个数c："))
            arr.append(c)
        except ValueError:
            c = None
            print("请输入数字！！！")
            continue

ma = max(arr)
mi = min(arr)
for i in arr:
    if i!=ma and i!=mi:
        print(ma," ",i," ",mi)




