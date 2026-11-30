from myfunction import factory_sum

print("start")


while(True):
    cmd = input("input command:(q,add, fac)")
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
    

print("end")