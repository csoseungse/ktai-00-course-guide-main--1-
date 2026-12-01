# menu 화면
def menu():
    print("고객관리 app")
    print("1. 고객등록")
    print("2. 고객전체조회")
    print("3. 고객조회")
    print("4. 고객삭제")
    print("5. 고객수정")

# 1.고객등록 화면
def create():
    print("~~~~~~~~~~")
    print("고객등록 화면")
    id = input("아이디:")
    name = input("이름:")
    age = input("나이:")
    level = input("레벨:")
        
def get ():
    print("~~~~~~~~~~")
    print("고객 전체조회 화면")
def read():
    print("~~~~~~~~~~")
    print("고객조회 화면")  
def delete():
    print("~~~~~~~~~~")
    print("고객삭제 화면")
def update():
    print("~~~~~~~~~~")
    print("고객수정 화면")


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

if __name__ == "__main__":
    print("start")
    app()
    print("end")
