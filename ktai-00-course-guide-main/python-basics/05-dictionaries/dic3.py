

stds=[
    {"name":"john", "age":31 }, 
    {"name": "kim", "age":41 },
    {"name": "sen", "age": 50}
    ]

print(type(stds ))
print(len(stds))

# 학생 이름과 나이 출력
# 이름은: john, 나이는:30살

for std in stds:
    print(std)
    print(f"이름은 {std['name']}, 나이는 {std['age']} 살입니다")

# 학생들의 나이 평균
total_age = 0
for std in stds:
    print(f"이름{std['name']} 나이 {std['age']}살")
    total_age += std['age']

average_age = total_age / len(stds)
print(f"학생들의 나이 평균: {average_age:.2f} 살")

