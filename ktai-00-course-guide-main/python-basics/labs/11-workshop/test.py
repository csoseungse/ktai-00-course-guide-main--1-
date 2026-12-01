cust_db = [] # 고객 데이터베이스

cust = dict() # 고객정보를 담을 딕셔너리 생성
cust["cust_id"] = "id001"
cust["cust_name"] = "홍길동"
cust["cust_age"] = 25
cust["cust_level"] = 1

cust_db.append(cust)

cust2 = dict() # 고객정보를 담을 딕셔너리 생성
cust2["cust_id"] = "id002"
cust2["cust_name"] = "김철수"
cust2["cust_age"] = 30
cust2["cust_level"] = 2

cust_db.append(cust)

cust3 = dict() # 고객정보를 담을 딕셔너리 생성
cust3["cust_id"] = "id003"
cust3["cust_name"] = "이말자"
cust3["cust_age"] = 50
cust3["cust_level"] = 3

cust_db.append(cust3)

print(cust_db)

input_id = "id002"
for index,cus in enumerate(cust_db):
    print(index,cus)
    if cus['cust_id'] == input_id:
        cust_db.pop(index)

# 전체 조회 출력 이쁘게
# id, name, age, level
print("아이디\t이름\t나이\t레벨")
for customer in cust_db:
    print(f"{customer['cust_id']}\t{customer['cust_name']}\t{customer['cust_age']}\t{customer['cust_level']}")

#id 가 id001인 고객정보 조회 출력

for customer in cust_db:
    if customer['cust_id'] == "id001":
        print(f"고객 정보: {customer['cust_name']}\t나이: {customer['cust_age']}\t레벨: {customer['cust_level']}")

# id 가 id002인 사용자 이름을 이말자로 변경 나이는 50, 레벨은 3으로
for customer in cust_db:
    if customer['cust_id'] == "id002":
        customer['cust_name'] = "이말자"
        customer['cust_age'] = 50
        customer['cust_level'] = 3
        print(f"수정된 고객 정보: {customer['cust_name']}\t나이: {customer['cust_age']}\t레벨: {customer['cust_level']}")   
print(cust_db)

# id 가 id001인 사용자 삭제
for customer in cust_db:
    if customer['cust_id'] == "id001":
        cust_db.remove(customer)    
        print("고객 정보가 삭제되었습니다.")