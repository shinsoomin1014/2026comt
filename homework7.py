import random

insert = int(input("시작하려면 500원을 투입하세요.:"))

home = 0
ant = 0

if insert == 500:
    for i in range(1, 6):
        result = random.randint(1, 9)

        while True:
            exp1 = int(input(f"{i}번째 스윙 위치(1~9)를 입력하세요."))

            if 1 <= exp1 <= 9:
                break
            else:
                print("1~9 사이의 숫자를 다시 입력하세요.")

        print("투구 위치는", result, "이다.",
              "스윙 위치는", exp1, "이다.")

        if exp1 == result:
            print("홈런이다.")
            home += 1

        elif (exp1-result)**2 == 1:
            print("안타이다.")
            ant += 1

        else:
            print("헛스윙이다.")

    print("게임 종료 안타 개수는", ant, "개이다.",
          "홈런 개수는", home, "개이다.")

else:
    print("500원을 투입해야 합니다.")