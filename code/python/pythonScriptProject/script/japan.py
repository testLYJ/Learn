import random


def process_file(input_file,output_file):
    """
    读取输入文件，将每一行的内容用反引号包裹，然后写入输出文件。

    :param input_file: 输入文件路径
    :param output_file: 输出文件路径
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as infile:
            for line in infile:
                arr1.append(line.strip())
        with open(output_file, 'r', encoding='utf-8') as infile:
            for line in infile:
                arr2.append(line.strip())
        # print(f"File processed successfully. Output saved to {output_file}")
    except FileNotFoundError:
        print(f"Error: The file {input_file} does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

# 示例用法
input_file = '../data/7c.txt'
output_file = '../data/7j.txt'
arr1 = []
arr2 = []
process_file(input_file,output_file)
i = 0
a = []
while(True):
    print('-------------------')
    i = i + 1
    ran = random.randint(0, len(arr1)-1)
    ran2 = random.randint(1, 2)
    if(i >= len(arr1)/2):
        print('GOOD!!!',i)
        for j in range(len(arr1)):
            if j==len(arr1)-1:
                i = 0
                a=[]

            if j not in a:
                ran = j
                break
    a.append(ran)
    if ran2 == 1:
        print(arr1[ran])
        user_input = input("请输入: ")
        if user_input == arr2[ran]:
            print("YES -" , i)
        else:
            print("NO -", i ,", " + arr2[ran])
    else:
        print(arr2[ran])
        user_input = input("请输入: ")
        if user_input == arr1[ran]:
            print("YES")
        else:
            print("NO, "+ arr1[ran])

