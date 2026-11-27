#1부터100까지 숫자 중 랜덤하게 10개를 뽑아 리스트에 저장하고, 그 리스트의 합과 평균을 구하는 프로그램을 작성하시오.

import random

# 1부터 100까지의 숫자에서 랜덤하게 10개를 선택
# 두자리수 랜덤 숫자 10개만 뽑아 리스트에 저장
num_list = [num for num in random.sample(range(1, 101), 10) if 10 <= num <= 99]
print("선택된 숫자들:", num_list)

# 리스트의 합과 평균을 구함
total = sum(num_list)
average = total / len(num_list)

print("리스트의 합:", total)
print("리스트의 평균:", average)


# 10개 숫자중 3의 배수만 출력
print("3의 배수들:")
for num in num_list:
    if num % 3 == 0:
        print(num)

#3의 배수의 합과 평균 
three_multiples = [num for num in num_list if num % 3 == 0]
three_multiple_sum = sum(three_multiples)
three_multiple_average = three_multiple_sum / len(three_multiples) if three_multiples else 0

print(f"3의 배수들의 합: {three_multiple_sum}")
print(f"3의 배수들의 평균: {three_multiple_average}")


#로또 당첨기
import random
lotto_numbers = random.sample(range(1, 46), 6)
print("이번 주 로또 당첨 번호:", lotto_numbers)