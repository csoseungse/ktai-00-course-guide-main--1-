# 구구단을 한 줄씩 자동으로 출력합니다.

for dan in range(2, 10):
    print(f"{dan}단")
    for i in range(1, 10):
        print(f"{dan} x {i} = {dan * i}")