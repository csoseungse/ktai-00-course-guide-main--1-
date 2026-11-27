# 사용자에게 숫자 하나를 입력받아 구구단을 출력합니다.

number = int(input("숫자를 입력하세요: "))

for i in range(1, 10):
    print(f"{number} x {i} = {number * i}")

# 가상분식 주문 금액을 영수증처럼 출력합니다.
num_list = [3500, 4000, 2500, 5000]

for order_number, amount in enumerate(num_list, start=1):
    print(f"{order_number}번 주문 : {amount}원")

total = sum(num_list)
average = total / len(num_list)

print(f"합계 : {total}원")
print(f"평균 : {average}원")

import statistics

num_list = [3500, 4000, 2500, 5000]
b=0
for a in range (0,4):
    b+= num_list[a]
c = statistics.mean(num_list)
print(f"합: {b}, 평균 {c}")