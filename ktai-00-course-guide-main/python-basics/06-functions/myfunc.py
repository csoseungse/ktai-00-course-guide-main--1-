def divide(num1,num2):
    result = 0
    if num2 != 0:
        result = num1 / num2
    else:
        result = "분모가 0이 아니어야 합니다"
    return result

# 특정 숫자가 오묜 1-num 까지 합을 구한다
# return 합니다

def factory_sum(num):
    result = 0
    for data in range(1, num+1):
        result += data
    return result

