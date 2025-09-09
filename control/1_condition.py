# 1_condition.py
import random

# 1. 조건문

'''
    * if문 구조

        if 조건식:
            # 조건을 만족하는 경우 실행할 내용
        elif 조건식2:
            # 조건을 만족하지 않고, 조건2를 만족하는 경우 실행할 내용
        else:
            모든 조건을 만족하지 않는 경우 실행할 내용
'''

'''
# * 숫자를 입력받아 짝수/홀수 판별

n = int(input("숫자를 입력해보세요 : "))

if (n % 2 == 0):
    print(f"{n}은(는) 짝수입니다!")
else:
    print(f"{n}은(는) 홀수입니다!")
'''

# age = int(input("나이를 입력해보세요 : "))

# if age >= 0:
#     if age >= 19:
#         print("성인입니다.")
#     else:
#         print("미성년자입니다.")
# else:
#     print("나이는 음수가 될 수 없습니다.")

# * 가위바위보 게임(단판)

'''
    사용자에게 가위, 바위, 보 중에 하나를 입력받고
    컴퓨터는 랜덤하게 하나를 선택한다.
    
    두 개의 값을 비교하여 승패를 결정

    승 ) 사용자 : 가위, 컴퓨터 : 보 / 사용자 : 바위, 컴퓨터 : 가위 / 사용자 : 보, 컴퓨터 : 바위
    패 ) 승의 반대 상황!
    비김 ) 같은 경우
    ----------------------------
    랜덤값 추출 : random 모듈 사용
                => 모듈 : 미리 만들어져 있는 기능(파일)
    * import random 추가해야 함!

    random.random() : 0 이상 1 미만의 실수(Math.random() 유사)
    random.randint(start, end) : start 이상 end 미만의 정수(Random 유사)
    random.choice(시퀀스) : 시퀀스에서 임의의 요소(데이터) 선택
'''
'''
rps = ["가위", "바위", "보"]
randomNum = random.randint(0, 3)
rpsComputer = rps[randomNum]
# rpsComputer = random.choice(rps)

# print(f"사용자 : {user}\t 컴퓨터 : {computer}")

# if user == rpsComputer:
# print("비겼습니다.")
# elif user == "가위" and rpsComputer == "보" ... 이기는 조건
# print("이겼습니다")
# else
# print("졌습니다")

rpsPlayer = input("가위, 바위, 보 중 하나를 입력하세요! : ")
print(f"컴퓨터는 {rpsComputer}를 냈습니다!")

if rpsPlayer != "가위" and rpsPlayer != "바위" and rpsPlayer != "보":
    print("가위 바위 보 중에 하나를 입력해주세요.")
elif rpsPlayer == "가위":
    if rpsComputer == "가위":
        print("비겼습니다.")
    elif rpsComputer == "바위":
        print("졌습니다.")
    else:
        print("이겼습니다.")
elif rpsPlayer == "바위":
    if rpsComputer == "가위":
        print("이겼습니다.")
    elif rpsComputer == "바위":
        print("비겼습니다.")
    else:
        print("졌습니다.")
else:
    if rpsComputer == "가위":
        print("졌습니다.")
    elif rpsComputer == "바위":
        print("이겼습니다.")
    else:
        print("비겼습니다.")
'''
rps = ["가위", "바위", "보"]

userScore = 0
computerScore = 0

# (사용자값, 컴퓨터값)
win_case = [("가위", "보"), ("바위", "가위"), ("보", "바위")]

while(True): 
    user = input("가위, 바위, 보 중 하나만 선택 : ")

    if user in rps:
            computer = random.choice(rps)

            if user == computer:
                print("비겼습니다!")
            elif (user, computer) in win_case:
                print("이겼습니다!")
                userScore += 1
            else:
                print("졌습니다!")
                computerScore += 1
            if userScore == 2:
                print("플레이어 승!")
                break
            elif computerScore == 2:
                print("컴퓨터 승!")
                break
            else:
                print("승부를 계속하죠!")
    else:
            print("잘못 입력했습니다!")

# if문 한 줄로 표현
'''
    자바에서의 삼항 연산자와 유사!

    참일 때 사용할 값 if 조건 else 거짓일 때 사용할 값
'''

# x = 10, result = ''

# if x % 2 == 0:
#     result = '짝수'
# else:
#     result = '홀수'
# 밑에 한줄로 변환!

x = 10

result = '짝수' if x % 2 == 0 else '홀수'