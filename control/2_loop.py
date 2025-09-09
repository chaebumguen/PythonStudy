# # 2_loop.py
import random

# # 반복문
# '''

#     * 기본 구조
    
#         for 변수명 in [반복 가능 객체]:     # 반복 가능한 객체 : 리스트, 튜플, 세트, 딕셔너리, 문자열, range
#             반복할 내용

#     * range 함수
#         range(stop) : 0부터 stop-1까지 1씩 증가하는 숫자들을 생성(시퀀스)
#         range(start, stop) : start부터 stop-1까지 1씩 증가하는 시퀀스 생성
#         range(start, stop, step) : start부터 stop-1까지 step씩 증가하는 시퀀스 생성
# '''
# # * 1 ~ 10까지 출력
# for i in range(1, 11):
#     print(i, end=" ")
# print()

# # * 리스트에 저장되어 있는 요소들을 출력
# colors = ["red", "black", "sky blue", "gray", "green"]
# for c in colors:
#     print(c, end=" ")
# print()

# #while문
# '''
#     * 기본 구조

#         while 조건식:
#             반복할 내용    
# '''

# * while문을 사용하여 1 ~ 10 출력
# n = 1
# while n <= 10:
#     print(n, end=" ")
#     # n++ # SyntaxError 오류 발생!!
#     # n = n + 1
#     n += 1

# while문을 사용하여 사용자 입력 exit인 경우 종료
# 그렇지 않으면 입력값 출력

# while True:
#     data = input("단어를 입력하세요 (exit을 입력할 경우 종료) : ")

#     if data == 'exit':      # 파이썬에서는 문자열의 값 비교 가능!
#         print("프로그램 종료")
#         break

#     print(f"입력된 값 : {data}")

#     # * 업앤다운 게임
#     # 1~100 사이의 숫자 맞추기 게임
#     '''
#         ex) 정답 = 55
#         사용자 : 20 Up!
#         사용자 : 60 Down!
#         사용자 : 55 정답!!
#     '''

print("=================Up & Down=================")
num = random.randint(1, 10000)

while True:
    inputNum = int(input("숫자를 맞춰보세요! : "))
    if num > inputNum:
        print("Up!")
    elif num < inputNum:
        print("down!")
    else:
        print(f"잘 하셨어요! 정답은 {num}!!")
        break

    # isdigit() : 값이 정수로 되어 있는지 아닌지 판별
    # if user.isdigit():