numbers = [10, 20, 30]
student = {"name": "민지", "age": 20}
print("목록의 값:", numbers[1])  # 1은 두 번째 위치입니다.
print("이름:", student["name"])


# 함수 안에는 계산을, 함수 밖에는 출력을 둡니다.
def add_numbers(first, second):
    # TODO: 두 수의 합계를 돌려주도록 return 뒤의 식을 바꿉니다.
    return first

result = add_numbers(3, 5)
print("합계:", result)

def double_number(number):  # 전달받은 수를 두 배로 만드는 함수입니다.
    return number * 2

result = double_number(4)  # 8을 돌려받아 result에 저장합니다.
print("함수 결과:", result)
print("하나 더한 값:", result + 1)  # return 값은 다른 계산에도 쓸 수 있습니다.