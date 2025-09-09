# practice1.py
'''
    입력 함수 : input(출력할 내용) : 입력된 값
            -> 기본적으로 입력된 값을 문자열 타입 리턴

        ex)     name = input("이름 입력 : ")
'''

# 1. 이름, 성별, 나이, 키 입력받아 출력
#  * 출력 형식 : 이름: xxx, 성별: xx, 나이: xx, 키: xx.xxcm
name = input("이름 입력 : ")
gender = input("성별 입력 : ")
age = input("나이 입력 : ")
height = input("키 입력 : ")
print(f"이름: {name} 성별: {gender} 나이: {age}살 키: {height}cm") 


# 2. 두 정수 입력받아 합, 차, 곱, 몫, 나머지 계산 후 출력
n1 = int(input("정수 1 : "))
n2 = int(input("정수 2 : "))
print("n1 + n2 = ", n1 + n2)
print("n1 - n2 = ", n1 - n2)
print("n1 * n2 = ", n1 * n2)
print("n1 / n2 = ", n1 / n2)
print("n1 % n2 = ", n1 % n2)

# 3. 영어 문자열 입력받아 앞 세 글자 출력
str = input("영어 문자열을 입력하세요 : ")
print("앞 세글자 : ", str[0:3])         # 인덱스 0은 생략 가능

# # 4. 실수 2개 입력받아 합, 차, 곱, 나누기 출력
f1 = float(input("실수 1 : "))
f2 = float(input("실수 2 : "))
print("f1 + f2 = ", f1 + f2)
print("f1 - f2 = ", f1 - f2)
print("f1 * f2 = ", f1 * f2)
print("f1 / f2 = ", f1 / f2)
print("f1 % f2 = ", f1 % f2)

# # 5. 두 수 입력받아 제곱과 제곱근 계산
n3 = int(input("정수 1 : "))
n4 = int(input("정수 2 : "))

print("첫 번째 수의 제곱 :", n3 ** 2, "첫 번째 수의 제곱근 :", n3 ** (1/2))
print("두 번째 수의 제곱 :", n4 ** 2, "두 번째 수의 제곱근 :", n4 ** (1/2))

# # 6. 문자열 입력받아 대문자/소문자/글자 수 출력
str2 = input("문자열을 입력하세요 : ")
print(str2.upper(), str2.lower(), len(str2))

# 7. 좋아하는 음식 3개 입력받아 리스트처럼 저장 후 출력
food1 = input("첫 번째 음식을 입력하세요 : ")
food2 = input("두 번째 음식을 입력하세요 : ")
food3 = input("세 번째 음식을 입력하세요 : ")

food_list = [ food1, food2, food3 ]

print(food_list)
print(food_list[0])
print(food_list[-1])

food_list.sort()

print(food_list)

food_list.sort(reverse=True)

print(food_list)
print()

# 8. 세 개의 숫자 입력받아 합과 평균 계산 후 출력
n5 = float(input("숫자 1 : "))
n6 = float(input("숫자 2 : "))
n7 = float(input("숫자 3 : "))

print("합 :", n5 + n6 + n7, "평균 :", (n5 + n6 + n7) / 3)

# 9. 문자열 입력받아 앞 3글자 + 뒤 2글자 합쳐서 출력
str3 = input("문자열을 입력하세요 : ")
print(str3[0:3] + str3[-2:])

# 10. 문자열 입력받아 대문자로 변환 후, 앞 5글자만 출력
str4 = input("문자열을 입력하세요 : ")
print((str4.upper())[0:5])