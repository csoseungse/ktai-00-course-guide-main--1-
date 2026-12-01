cust_db = [] # 고객 데이터베이스

cust = dict() # 고객정보를 담을 딕셔너리 생성
cust["cust_id"] = "id001"
cust["cust_name"] = "홍길동"
cust["cust_age"] = 25
cust["cust_level"] = 1
print(cust)

cust_db.append(cust)

cust2 = dict() # 고객정보를 담을 딕셔너리 생성
cust2["cust_id"] = "id002"
cust2["cust_name"] = "김철수"
cust2["cust_age"] = 30
cust2["cust_level"] = 2
print(cust2)

cust_db.append(cust2)

print(cust_db)