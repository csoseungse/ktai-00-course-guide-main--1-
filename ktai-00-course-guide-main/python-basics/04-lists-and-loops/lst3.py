num_list = list(range(1, 101))

#홀수만 출력

for num in num_list:#반복문
    if num % 2 == 1:
        print(num)  

#홀수들의 합 출력                   
odd_sum = 0
for num in num_list:
    if num % 2 == 1:
        odd_sum += num

print("홀수들의 합:", odd_sum)

even_sum = 0
for num in num_list:
    if num % 2 == 0:
        even_sum += num

num_list = list(range(1, 101))
print("짝수들의 합:", even_sum)

