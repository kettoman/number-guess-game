import random

def main():
    number = random.randint(1, 100)
    print("1から100までの数を当ててください！")

    while True:
        try:
            guess = int(input("予想を入力: "))
        except ValueError:
            print("数字を入力してください。")
            continue

        if guess < number:
            print("もっと大きいです")
        elif guess > number:
            print("もっと小さいです")
        else:
            print("正解！おめでとうございます！")
            break

if __name__ == "__main__":
    main()
