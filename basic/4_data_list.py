# 리스트 -> 배열 / ArrayList
# 특징 => 중복 허용, 순서 유지, 가변(수정 가능)

fruits = ["사과", "배", "딸기", "복숭아", "바나나"]

# 인덱싱
print("첫 번째 과일 : ", fruits[0])
print("마지막 과일 : ", fruits[-1])                 # 리스트 끝에서부터 접근!

# 슬라이싱
print("두번째, 세번째 과일 : ", fruits[1 : 3])       # 1, 2 인덱스로 접근

# 리스트에 데이터 추가
fruits.append("무화과")
print(fruits)

fruits.insert(3, "두리안")                         # insert() : 인덱스를 지정하여 추가!
print(fruits)

fruits.extend(["메론", "수박"])                    # extend() : 리스트 끝에 추가!
print(fruits)

fruits.pop()                                      # pop() : 리스트 끝의 데이터를 삭제
print(fruits)
item = fruits.pop()
print(item)

fruits.remove("두리안")                            # 데이터를 지정하여 삭제
print(fruits)

# 정렬
nums = [5, 3, 9, 1]
nums.sort(reverse=True)
print(nums)
# nums.sort()
# print(nums)
# nums.reverse()
# print(nums)

words = ["apple", "banana", "cat"]
words.sort(key=len, reverse=True)
print(words)