# 연령대별 인구와 사망률을 이용해 사망자 수를 계산합니다.
age_groups = ["10대", "20대", "30대", "40대", "50대", "60대", "70대"]
populations = [1000000, 1200000, 1500000, 1800000, 2000000, 2200000, 2500000]
mortality_rates = [5, 10, 12, 15, 16, 18, 20]

total_deaths = 0

for age, population, rate in zip(age_groups, populations, mortality_rates):
    deaths = population * rate // 100
    total_deaths = total_deaths + deaths
    print(f"{age}: 사망자 {deaths:,}명")

print("전체 사망자:", f"{total_deaths:,}", "명")
