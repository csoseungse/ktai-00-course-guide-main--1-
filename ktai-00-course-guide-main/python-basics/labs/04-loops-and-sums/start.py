total = 0
for number in range(1, 6):
    total += number  # 이번 수를 이전 합계에 더합니다.
    count += 1 # count에 숫자의 개수를 저장합니다.
print(total)    

#평균 출력  
average = total / count  # 합계를 5로 나누어 평균을 계산합니다.
print("평균:", average)

#홀수의 합 출력
odd_total = 0
for number in range(1, 6):
    if number % 2 != 0:  # 홀수인지 확인합니다.
        odd_total += number  # 홀수이면 합계에 더합니다.
print("홀수의 합:", odd_total)  

#짝수의 합 출력
even_total = 0      
for number in range(1, 6):
    if number % 2 == 0:  # 짝수인지 확인합니다.
        even_total += number  # 짝수이면 합계에 더합니다.       
print("짝수의 합:", even_total)

