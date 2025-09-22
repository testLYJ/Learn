import random

def generate_number():
    return ''.join(random.sample('123456789', 4))

def guess_number():
    number = generate_number()
    attempts = 0

    print("猜数字游戏开始！请猜测一个由四个不重复的0-9之间的数字。")

    while True:
        attempts += 1
        guess = input("请输入你猜测的数字：")
        if len(guess) != 4 or not guess.isdigit():
            print("输入错误，请输入四个数字。")
            continue

        a = sum(1 for i, j in zip(guess, number) if i == j and i == j)
        b = sum(1 for i in guess if i in number) - a

        print(f"{a}A{b}B")

        if guess == number:
            print(f"恭喜你！在第{attempts}次尝试后猜对了数字！")
            again = input("再来一局？(y/n)：")
            if(again.lower() == "n"):
                break
            else:
                guess_number()
                break

if __name__ == "__main__":
    guess_number()