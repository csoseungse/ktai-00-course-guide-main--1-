from myfunction import factory_sum , get_customer 

print("start")


while(True):
    cmd = input("input command:(q,add, fac, get)")
    if cmd == "q":
            break
    elif cmd == "add":
          print("두개의 수를 입력 받아 합을 구함")
          num1=int(input("첫수:"))
          num2=int(input("둘째수:"))
          total= num1+num2
          print(total)
    elif cmd == "fac":
          print("수 한개 입력.")
          num = int(input("수 한개 입력:"))
          total = factory_sum(num)
          print(f"결과는: {total}")
    elif cmd == "get":
          print("고객번호 입력")
          num = input("고객번호 입력 6자리:")
          result = None
          result = get_customer(num) #함수호출
          print(f"아이디{result['cust_id']} 이름{result['name']}  ")


          #고객정보 데이터에서
          #고객번호 정보 조회 해서
          #해당 고객번호 조회
    

print("end")