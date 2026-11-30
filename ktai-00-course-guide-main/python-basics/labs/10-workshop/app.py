from myfunction import factory_sum , get_customer , getall_customer #함수정의

print("start")


while(True):
    cmd = input("input command:(q,add, fac, get, all)")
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

          print(result)
          print(f"아이디{result['cust_id']} 이름{result['name']}  ")

    elif cmd== "all":
          print("모든 고객정보 조회")
          result = getall_customer()
          total = 0
          print("아이디\t\t이름\t\t나이")
          for cust in result:
            total += cust["age"]
            print(f"{cust['cust_id']}\t\t{cust['name']}\t\t{cust['age']}")
            print (total)
            print(total/len(result))
          # 고객 나이의 평균
           # 해당나이를 리스트에 담고
           # 리스트의 합을 구하고, 고개숫자로 나눈다
        

          total_age = 0
          for cust in result:
            total_age += cust["age"]

          if len(result) > 0:
            average_age = total_age / len(result)
            print(f"고객 나이의 평균: {average_age}")
          else:
            print("고객 나이의 평균: 0")
    

print("end")