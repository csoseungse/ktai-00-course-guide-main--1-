std={"name": "Alice", "age": 25, "city": "New York", "score":[90, 85, 95]}

name = std["name"]
age = std["age"]
city = std["city"]
score = std["score"]
#학생 점수 평균
total = sum(score)
average = total / len(score)
print("학생 점수 평균:", average)

# score 첫번째와 세번째 점수의 합과 평균
first_and_third_sum= score