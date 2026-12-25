import random

answer = random.randint(0, 9)
time = 0

while True:
    try:
        guess = int(input("0〜9の数字を入力してください: "))
    except ValueError:
        print("数字を入力してください")
        continue

    time += 1

    if guess < answer:
        print("それより大きいです")
    elif guess > answer:
        print("それより小さいです")
    else:
        print("正解！おめでとうございます")
        print(f"{time}回で正解しました")
        break
