# practice2.py

# 1. 연도를 입력 받아 윤년인지 아닌지 출력
'''
    * 윤년 판별 기준
      - 연도가 4의 배수이면 윤년
        이때, 100의 배수이면 윤년이 아님
        하지만, 400의 배수이면 윤년

                    4의 배수     100의 배수     400의 배수      윤년 여부
      ex) 2020  =>     O           X             X              O
          1900  =>     O           O             X              X
          2000  =>     O           O             O              O
          2023  =>     X           X             X              X
'''

# year = int(input("연도를 입력해보세요 : "))

# if(year % 100 == 0):
#     if(year % 400 == 0):
#       print("윤년입니다.")
#     else:
#       print("윤년이 아닙니다.")
# elif(year % 4 == 0):
#    print("윤년입니다.")
# else:
#    print("윤년이 아닙니다.")
    

# 2. 1 ~ 100 까지의 3의 배수 합 출력

# total = 0

# for n in range(1, 100, 3):
#   if n / 3 >= 1 :
#     total += n
#   else :
#     continue

# print("1부터 100까지 값 중 3의 배수 총 합 :", total)


# print("1부터 100까지 값 중 3의 배수 총 합 : ")

# 3. 구구단 출력 (2단 ~ 9단)
'''
**** 출력 형식 ****
    2 x 1 = 2   3 x 1 = 3   4 x 1 = 4   ...  9 x 1 = 9
    2 x 2 = 4   3 x 2 = 6   4 x 2 = 8   ...  9 x 2 = 18
    2 x 3 = 6   3 x 3 = 9   4 x 3 = 12   ...  9 x 3 = 27
    ...
    2 x 9 = 18   3 x 9 = 27   4 x 9 = 36   ...  9 x 9 = 81
'''

for i in (range(1, 10)):
  for j in (range(2,10)):
    print("{j} * {i} = {i * j}", end='\t')
  print()

# 4. 문자열을 입력 받아 길이가 5 이상이면 "길어요" 출력. 그렇지 않으면 입력된 값 출력

# str = input("문자열을 입력해보세요. : ")

# if (len(str) >= 5):
#   print("길어요")
# else:
#   print(str)
  



# 5. 1 ~ 31까지 숫자를 모두 출력하되, 값에 3 또는 6 또는 9가 포함된 경우 "짝👏" 출력

# numsInString = []

# for i in range(1, 32):
#     numsInString.append(str(i))

# print(numsInString)

# for j in range(1, 32):
#   if ('3' in numsInString[j-1]) or ('6' in numsInString[j-1]) or ('9' in numsInString[j-1]):
#     print(numsInString[j-1], "짝")
#   else:
#     print(numsInString[j-1])

# for q in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13' ,'14', '15' ,'16', '17', '18' ,'19', '20', '21', '22', '23', '24', '25', '26', '27' ,'28', '29', '30', '31']:
#       if ('3' in q) or ('6' in q) or ('9' in q):
#             print(q, "짝")