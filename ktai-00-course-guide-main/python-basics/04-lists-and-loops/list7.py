# 1초마다 랜덤수를 리스트에 추가하는 프로그램입니다.

import random
import time

num_list = [1, 2, 3, 4, 5]

for second in range(20):
    random_number = random.randint(1, 100)
    num_list.append(random_number)
    print(f"{second + 1}초: {random_number} 추가")
    time.sleep(1)

print("마지막 리스트:", num_list)