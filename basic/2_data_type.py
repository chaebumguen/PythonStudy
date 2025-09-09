# 변수 선언

name = "홍길동"
age = 20            # 정수
height = 172.5      # 실수
is_student = True   # bool

print("=== 변수의 타입 확인 ===") # 변수에 담겨진 값의 타입
print(name, " : ", type(name))              # str
print(age, " : ", type(age))                # int
print(height, " : ", type(height))          # float
print(is_student, " : ", type(is_student))  # bool

# 여러 변수 동시에 선언
x, y, z = 10, 5.5, "Hi"
print(x, y, z)
print(x)

# 타입 변환

# 문자열 -> 정수
str1 = "123"
i1 = str1           # 문자열 대입
i1 = int(str1)
print("str1 -> i1 : ", i1, type(i1))

# 문자열 -> 실수
str2 = "3.141592"
f1 = str2
f1 = float(str2)
print("str2 -> f1 : ", f1, type(f1))

# 실수 -> 문자열
str3 = str(f1)
print("f1 -> str3 : ", str3, type(str3))

# 정수 -> 실수
i2 = 55
f2 = float(i2)
print("i2 -> f2 : ", f2, type(f2))

# 실수 -> 정수
f3 = 9.99
i3 = int(f3)
print("f3 -> i3 : ", i3, type(i3))

# 문자열 -> boolean(논리)
str4 = "True"
b1 = bool(str4)
print("str4 -> b1 : ", b1, type(b1))

# 숫자 -> 불리언
i4 = 0
b2 = bool(i4)
print("i4 -> b2 : ", b2, type(b2))
print(bool(212)) # -> 0 외엔 다 true!