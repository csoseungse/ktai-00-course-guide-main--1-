#1부터100까지 숫자 중 랜덤하게 10개를 뽑아 리스트에 저장하고, 그 리스트의 합과 평균을 구하는 프로그램을 작성하시오.

import random

# 1부터 100까지의 숫자에서 랜덤하게 10개를 선택
num_list = random.sample(range(1, 101), 10)
print("선택된 숫자들:", num_list)

# 리스트의 합과 평균을 구함
total = 0
for num in num_list:
    total = total + num

average = total / len(num_list)
print("리스트의 합:", total)
print("리스트의 평균:", average)

# 10개 숫자중 3의 배수만 출력
three_multiple_sum = 0
three_multiple_count = 0
print("3의 배수들:")
for num in num_list:
    if num % 3 == 0:
        print(num)
        three_multiple_sum = three_multiple_sum + num
        three_multiple_count = three_multiple_count + 1

#3의 배수의 합과 평균 
if three_multiple_count > 0:
    three_multiple_average = three_multiple_sum / three_multiple_count
else:
    three_multiple_average = 0

print("3의 배수들의 합:", three_multiple_sum)
print("3의 배수들의 평균:", three_multiple_average)