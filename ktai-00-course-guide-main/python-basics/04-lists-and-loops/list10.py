# 일주일의 미세먼지 수치를 확인하고 행동 요령을 출력합니다.
import random

# 10~150 사이의 중복 없는 수치 7개
week_pm = random.sample(range(10, 151), 7)
bad_days = []

print("일주일 미세먼지 수치:", week_pm)

for day, pm in enumerate(week_pm, start=1):
    if pm >= 81:
        print(f"{day}일차: {pm} [나쁨] 마스크를 꼭 착용하세요!")
        bad_days.append(pm)
    elif pm >= 31:
        print(f"{day}일차: {pm} [보통] 야외 활동하기 무난합니다.")
    else:
        print(f"{day}일차: {pm} [좋음] 창문을 열고 환기하세요!")

if bad_days:
    bad_average = sum(bad_days) / len(bad_days)
    print(f"나쁨 날의 평균 수치: {bad_average:.1f}")
else:
    print("나쁨 날의 평균 수치: 없음")