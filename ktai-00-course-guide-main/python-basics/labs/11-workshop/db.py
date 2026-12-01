cust_db = [
    {"id": "id001", "name": "홍길동", "age": 25, "level": 1},
    {"id": "id002", "name": "김말자", "age": 30, "level": 2},
    {"id": "id003", "name": "이말자", "age": 50, "level": 3},
    {"id": "id004", "name": "박영희", "age": 28, "level": 2},
    {"id": "id005", "name": "이말자", "age": 35, "level": 1}
]

def insert(id:str, name:str, age:int, level:int):
    """ 고객 정보를 입력합니다. """
    print(type(id), type(name), type(age), type(level))
    for customer in cust_db:
        if customer['id'] == id:
            print("이미 존재하는 고객입니다.")
            return None

    cust = {"id": id, "name": name, "age": age, "level": level}
    cust_db.append(cust)
    return cust

def select_all():
    print("전체 고객 정보 리턴:")
    result = dict()
    result['avg'] = 40
    result['customers'] = cust_db
    
    return result


def select_one(id):
    for customer in cust_db:
        if customer['id'] == id:
            print(f"고객 정보: ID: {customer['id']}, 이름: {customer['name']}, 나이: {customer['age']}, 레벨: {customer['level']}")
            return customer
    print("고객을 찾을 수 없습니다.")
    return None

def delete(id):
    # 삭제하고자 하는  id 가 존재하는지 확인 후 삭제
    for customer in cust_db:
        if customer['id'] == id:
            break
    else:
        return None
    for index, cust in enumerate(cust_db):
        if cust['id'] == id:
            cust_db.pop(index)
            return cust


def update(id: str, name: str, age: str, level: str):
    for customer in cust_db:
        if customer['id'] == id:
            if name:
                customer['name'] = name
            if age:
                customer['age'] = int(age)
            if level:
                customer['level'] = int(level)
            print("고객 정보가 수정되었습니다.")
            return customer
    print("고객을 찾을 수 없습니다.")

def search_by_name(name: str):
    customers = []
    for customer in cust_db:
        if customer['name'] == name:
            customers.append(customer)
    return customers

def search_by_name_partial(name: str):
    customers = []
    for customer in cust_db:
        if name in customer['name']:
            customers.append(customer)
    return customers

def search_by_level(level: int):
    customers = []
    for customer in cust_db:
        if customer['level'] == level:
            customers.append(customer)
    return customers