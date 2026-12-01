
from db import insert, select_all, select_one, delete as remove, update as modify


def set_level(level:int):
    if level == 1:
        return "gold"
    elif level == 2:
        return "silver"
    elif level == 3:
        return "bronze"
    else:
        return "none"

# menu 화면
def menu():
    print("고객관리 app")
    print("1. 고객등록")
    print("2. 고객전체조회")
    print("3. 고객조회")
    print("4. 고객삭제")
    print("5. 고객수정")
    print("6. 이름조회")
    print("7. 이름부분조회")

# 1.고객등록 화면
def create():
    print("~~~~~~~~~~")
    print("고객등록 화면")
    id = input("아이디:")
    name = input("이름:")
    age = int(input("나이:"))
    level = int(input("레벨:"))
    cust =insert(id, name, int(age), int(level))
    if cust == None:    
        print(f"{id}는 이미 존재하는 고객입니다.")
    else:
        print(f"등록된 고객 정보: ID: {cust['id']}, 이름: {cust['name']}, 나이: {cust['age']}, 레벨: {cust['level']}")    
    

def get ():
    print("~~~~~~~~~~")
    print("고객 전체조회 화면")
    #customers type: list[dict]
    # 2 개가 나오게 (고객리스트, 나이평균)
    result = select_all()
    print(f"나이 평균: {result['avg']}")
    for customer in result['customers']:
        print(f"ID: {customer['id']}\t 이름: {customer['name']}\t 나이: {customer['age']}\t 레벨: {set_level(customer['level'])}")
    #나이의 합계 출력
    total_age = sum(customer['age'] for customer in result['customers'])
    print(f"나이 합계: {total_age}")
    #나이의 평균 출력
    avg_age = total_age / len(result['customers']) if result['customers'] else 0
    print(f"나이 평균: {avg_age}")

def read():
    print("~~~~~~~~~~")
    print("고객 한명 조회 화면")  
    cust_id = input("조회할 고객 아이디:")
    cust =select_one(cust_id)
    if cust== None:
        print("고객을 찾을 수 없습니다.")
    else:
        print(f"ID: {cust['id']}\t 이름: {cust['name']}\t 나이: {cust['age']}\t 레벨: {set_level(cust['level'])}")

def delete():
    print("~~~~~~~~~~")
    print("고객삭제 화면")
    cust_id = input("삭제할 고객 아이디:")
    cust = remove(cust_id)
    if cust== None:
        print("고객을 찾을 수 없습니다.")
    else:
        print(f"삭제된 고객 정보: ID: {cust['id']}")


def update():
    print("~~~~~~~~~~")
    print("고객수정 화면")
    cust_id = input("수정할 고객 아이디:")
    name = input("수정할 이름(수정하지 않으려면 엔터):")
    age = input("수정할 나이(수정하지 않으려면 엔터):")
    level = input("수정할 레벨(수정하지 않으려면 엔터):")
    customer = modify(cust_id, name, age, level)
    if customer == None:
        print("고객을 찾을 수 없습니다.")
    else:
        print(f"{customer['id']} 고객 정보가 수정되었습니다.")

# 이름으로 고객 조회
def search_by_name():
    print("~~~~~~~~~~")
    print("이름으로 고객 조회 화면")
    name = input("조회할 고객 이름:")
    customers = search_by_name(name)
    if customers:
        for customer in customers:
            print(f"ID: {customer['id']}\t 이름: {customer['name']}\t 나이: {customer['age']}\t 레벨: {set_level(customer['level'])}")
    else:
        print("고객을 찾을 수 없습니다.")

# 성빼고 이름만으로 고객조회
def search_by_name_partial():
    print("~~~~~~~~~~")
    print("이름으로 고객 조회 화면")
    name = input("조회할 고객 이름:")
    customers = []
    for customer in select_all():
        if name in customer['name']:
            customers.append(customer)
    if customers:
        for customer in customers:
            print(f"ID: {customer['id']}\t 이름: {customer['name']}\t 나이: {customer['age']}\t 레벨: {set_level(customer['level'])}")
    else:
        print("고객을 찾을 수 없습니다.")

# main 화면
def app():
    menu()
    while True:
        cmd = input(" input cmd:")
        if cmd == "q":
            print("종료")
            break
        elif cmd == "1":
            create()            
        elif cmd == "2":
            get()            
        elif cmd == "3":
            read()           
        elif cmd == "4":
            delete()               
        elif cmd == "5":
            update()       
        elif cmd == "6":
            search_by_name()
        elif cmd == "7":
            search_by_name_partial()

if __name__ == "__main__":
    print("start")
    app()
    print("end")
