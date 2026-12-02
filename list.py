# # # 1.
# # numbers=[10,20,30,40]
# # index=0
# # while index<len(numbers):
# #     print(numbers[index])
# #     index+=1

# # 2.
# numbers=[10,20,30,40,50,60,70,80,90]
# numbers.append(100)
# print(numbers)
# numbers.append([110,120])
# print(numbers)

# # 3.
# numbers=[10,20,30,40,50,60,70,80,90]
# numbers.insert(8,89)
# print(numbers)

# # 4.
# numbers.extend([100,110])
# print(numbers)

# # 5.
# numbers.remove(70)
# print(numbers)

# # 6.
# numbers.pop()
# print(numbers)
# numbers.pop(8)
# print(numbers)


# # 7.
# marks = [
#     [80, 75, 90],
#     [65, 85, 70],
#     [95, 90, 88]
# ]
# for i in range(len(marks)):
#     count=0

#     for j in range(len(marks[i])):
#         count+=marks[i][j]
#     print(f"The average marks for the student no.{i+1} is {count/len(marks[i]):.2f}")

# # # 8.
# marks = [
#     [80, 75, 90],
#     [65, 85, 70],
#     [95, 90, 88]
# ]
# for j in range(len(marks)):
#     count=0
#     for i in range(len(marks[j])):
#         count+=marks[i][j]
#     print(f"The avrage of the subject no{j+1} is {count/len(marks):.2f}")

# # 9.
# numbers=[
#     [0,0,0],
#     [0,0,0],
#     [0,0,0]
# ]
# count=0
# for j in range(len(numbers)):
#     if j%2==0:
#         for i in range(0,len(numbers[j])):
#             count+=1
#             numbers[i][j]=count
#     else:
#         for k in range(len(numbers[j])-1,-1,-1):
#             count+=1
#             numbers[k][j]=count
# for l in numbers:
#     print(l)

# 10.
