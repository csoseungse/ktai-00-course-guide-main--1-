cust_db = [
    {"id": "id001", "name": "홍길동", "age": 25, "level": 1},
    {"id": "id002", "name": "김철수", "age": 30, "level": 2},
    {"id": "id003", "name": "이말자", "age": 50, "level": 3},
    {"id": "id004", "name": "박영희", "age": 28, "level": 2},
]

def insert(id:str, name:str, age:int, level:int):
    """ 고객 정보를 입력합니다. """
    cust = {}
    cust["cust_id"] = id
    cust["cust_name"] = name
    cust["cust_age"] = age
    cust["cust_level"] = level
    cust_db.append(cust)
    print(f"{len(cust_db)}개의 고객 정보가 입력되었습니다.")

def select_all():
    print("전체 고객 정보 리턴:")

    return cust_db

def select_one(id):
    for customer in cust_db:
        if customer['cust_id'] == id:
            print(f"고객 정보: ID: {customer['cust_id']}, 이름: {customer['cust_name']}, 나이: {customer['cust_age']}, 레벨: {customer['cust_level']}")
            return customer
    print("고객을 찾을 수 없습니다.")
    return None

def delete(id):
    for customer in cust_db:
        if customer['cust_id'] == id:
            cust_db.remove(customer)
            print("고객 정보가 삭제되었습니다.")
            return
    print("고객을 찾을 수 없습니다.")

def update(id, name=None, age=None, level=None):
    for customer in cust_db:
        if customer['cust_id'] == id:
            if name is not None:
                customer['cust_name'] = name
            if age is not None:
                customer['cust_age'] = age
            if level is not None:
                customer['cust_level'] = level
            print("고객 정보가 수정되었습니다.")
            return
    print("고객을 찾을 수 없습니다.")