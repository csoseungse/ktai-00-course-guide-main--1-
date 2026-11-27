num_list = list(range(1, 11))
# 홀수들의 합 출력
odd_sum = 0
for num in num_list:
    if num % 2 == 1:
        odd_sum += num
print("홀수들의 합:", odd_sum)

# 평균 출력
average = odd_sum / len([num for num in num_list if num % 2 == 1])
print("홀수들의 평균:", average)
