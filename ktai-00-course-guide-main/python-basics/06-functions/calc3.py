from myfunc import factory_sum

# 입력 받은 숫자 만큼 1-n 까지의 합을 구해라

num = int(input("input number"))

result = 0
result = factory_sum(num)
print(result)