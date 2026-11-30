stds =[
    {"name": "Alice", "age": 25, "city": "New York", "score":[70, 85, 95]},
    {"name": "john", "age": 30, "city": "New York", "score":[90, 80, 95]},
    {"name": "oh", "age": 40, "city": "New York", "score":[100, 85, 95]},
]
# 학생들의 나이 평균 출력
total =0 
age_list = []
std_total= 0
count = 0
for std in stds:
    # 과목의 합 갯수 구하기
    count += len(std["score"])
    # 나이 최대 최소를 구하는 코드
    age = std["age"]
    age_list.append(age)
    # 나이 합 과 평균을 위한 코드
    total += age
    score_list = std["score"]
    score_total = sum(score_list)
    std_total += score_total
    print(f"{std['name']} 합계:{sum(score_list)}")
    print(f"{std['name']} 학생의 점수 합계: {score_total}")

print(std_total)
print(count)

# print(total)
# print(total/len(stds))
# print(min(age_list))
# print(max(age_list))


# 나이 최대 최소 값 출력
# 학생들의 점수합계 출력
# 학생들의 모든 점수 합 출력
# 평균

total_age = 0
all_scores_total = 0
all_scores_count = 0
ages = []

for std in stds:
    total_age += std["age"]
    ages.append(std["age"])

    score_total = sum(std["score"])
    all_scores_total += score_total
    all_scores_count += len(std["score"])
    print(f"{std['name']} 학생의 점수 합계: {score_total}")
    print(f"{std['name']} 학생의 점수 평균: {score_total / len(std['score']):.2f}")

average_age = total_age / len(stds)
print(f"학생들의 나이 평균: {average_age:.2f}살")
print(f"나이 최대값: {max(ages)}살")
print(f"나이 최소값: {min(ages)}살")
print(f"학생들의 모든 점수 합: {all_scores_total}")
print(f"학생들의 모든 점수 평균: {all_scores_total / all_scores_count:.2f}")