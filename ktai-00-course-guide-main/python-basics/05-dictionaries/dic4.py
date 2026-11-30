stds =[
    {"name": "Alice", "age": 25, "city": "New York", "score":[70, 85, 95]},
    {"name": "john", "age": 30, "city": "New York", "score":[90, 80, 95]},
    {"name": "oh", "age": 40, "city": "New York", "score":[100, 85, 95]},
]
# 학생들의 나이 평균 출력
age_list = []
for std in stds:
    age = std["age"]
    age_list.append(age)
    total += age
print(total)
print(total/len(stds))
print(min(age_list))
print(max(age_list))


# 나이 최대 최소 값 출력
# 학생들의 점수합계 출력
# 학생들의 모든 점수 합 출력

total_age = 0
all_scores_total = 0
ages = []

for std in stds:
    total_age += std["age"]
    ages.append(std["age"])

    score_total = sum(std["score"])
    all_scores_total += score_total
    print(f"{std['name']} 학생의 점수 합계: {score_total}")

average_age = total_age / len(stds)
print(f"학생들의 나이 평균: {average_age:.2f}살")
print(f"나이 최대값: {max(ages)}살")
print(f"나이 최소값: {min(ages)}살")
print(f"학생들의 모든 점수 합: {all_scores_total}")