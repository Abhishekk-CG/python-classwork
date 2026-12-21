# # 1.
# import os
# print(os.getcwd())

# # 2.
# s = "A man, a plan, a canal: Panama"
# class Solution(object):
#     def isPalindrome(self, s):
#         s=s.lower()
#         result=""
#         for char in s:
#             if char.isalnum():
#                 result+=char
#         if result==result[::-1]:
#             return True
#         else:
#             return False

# # 3.
# s = ["h","e","l","l","o"]
# s="".join(s)
# print(s[::-1].split(","))

# class Solution(object):
#     def detectCapitalUse(self, word):
#         for char in word:
#             if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
#                 result=True
#             else:
#                 result=False
#                 return result
#         return result
 

# # 4.
# num=14
# count=0
# while num!=0:
#     if num%2==0:
#         num//=2
#         count+=1
#     else:
#         num-=1
#         count+=1
# print(count)

# # 5.
# sentences = ["alice and bob love leetcode", "i think so too", "this is great thanks very much"]
# highest_length=0
# for sentence in sentences:
#     words=[]
#     words.extend(sentence.split())
#     if len(words)>highest_length:
#         highest_length=len(words)
# print(highest_length)


# # 6.
# address = "1.1.1.1"
# list=[]
# for element in address:
#     if element==".":
#         list.append("[.]")
#     else:
#         list.append(element)

# print("".join(list))

# # 7.
# jewels = "aA"
# stones = "aAAbbbb"
# count=0
# for jewel in jewels:
#     if jewel in stones:
#         count+=stones.count(jewel)
# print(count)

# # 8.
# nums = [1,2,3,1,1,3]
# count=0
# for i in range(len(nums)):
#     for j in range(i+1,len(nums)):
#         if nums[i]==nums[j]:
#             count+=1
# print(count)

# # 9.
# nums = [4,1,2,1,2]
# for i in range(len(nums)):
#     count=nums.count(nums[i])
#     if count==1:
#         print(nums[i])

# # 10.
# with open("index.txt","r",encoding="utf-8") as file:
#     print(file.closed)
# print(file.closed)

# # 11.
# list=[]
# total=0
# for i in range(6):
#     marks=int(input("Enter the marks of subject: "))
#     list.append(marks)
#     list=sorted(list,reverse=True)
#     file=open("index.txt","a",encoding="UTF-8")
#     file.write(f"subject{i+1}: {str(marks)}\n")
# for j in range(5):
#     total+=list[j]
# file.write(f"Your percentage for best of 5 subjects are {total/5}%")
# file.close()

# # 12.
# n=int(input("Enter the total number of subjects that you have: "))
# list=[]
# for i in range(n):
#     marks=int(input("Enter the marks of subject: "))
#     file=open("index.txt","w",encoding="UTF-8")
#     file.write(f"subject{i+1}: {str(marks)} \n")
#     file.close()
#     file=open("index.txt","r",encoding="UTF-8")
#     lines=file.readline()
#     lines=lines.split(" ")

# 13.
# nums=[9,6,4,2,3,5,7,0,1]
# nums=sorted(nums)
# for num in nums:
#     if (num+1) not in nums:
#         print(num+1)

# # 14.
# nums=[0,1,0,3,12]
# nums.sort()
# print(nums)
# for num in nums:
#     if num==0:
#         nums.remove(0)
#         nums.append(0)
# print(nums)

# # 15.
# nums = [2,14,18,22,22]
# for num in nums:
#     if nums.count(num)>=2:
#         print(True)
    
# # 16.
# n=15
# list=[]
# for i in range(1,n+1):
    
#     if i<=n:
#         if i%3==0:
#             list.append("FIZZ")
#         elif i%5==0:
#             list.append("BUZZ")
#         elif i%15==0:
#             list.append("FIZZBUZZ")
#         else:
#             list.append(i)
    
# print(list)


# # 17.
# nums = [1,1,1,1,1]
# list=[]
# for i in range(len(nums)):
#     if i==0:
#         list.append(nums[i])
#     else:
#         list.append(nums[i-1]+nums[i])
# print(list)

# # 18.
# import json
# with open("student.json","r",encoding="utf-8") as file:
#     data=json.load(file)
#     print(data[0]["name"])

# # 19.
# accounts = [[1,2,3],[3,2,1]]
# highest=0
# for list in accounts:
#     count=0
#     for nums in list:
#         count+=nums
#     if count>highest:
#         highest=count
# print(highest)

# num=13
# binary=""
# if num==0:
#     binary="0"

# # 21.
# nums = [12,345,2,6,7896]
# count=0
# for num in nums:
#     if len(str(num)) % 2 == 0:
#         count+=1
# print(count)

# # 22.
# # uses of seek:- it simply brings the pointer to the starrting of the file.
# file=open("greet.txt","r",encoding="utf-8")
# print(file.read())
# print(file.read() == "")
# file.seek(0)
# print(file.read())

# # 23.
# import json
# with open("student.json","r",encoding="utf-8") as file:
#     student=json.load(file)
#     print(student[0]["name"])

# 24.
import json
with open("students.json","r",encoding="utf-8") as file:
    students=json.load(file)
students.append({'name': 'Priya', 'marks': 85})
with open("students.json","w",encoding="utf-8") as file:
    json.dump(students,file,indent=4,ensure_ascii=False)


# 25.
import json
with open("students.json","r",encoding="utf-8") as file:
    students=json.load(file)
    for student in students:
        if student["marks"] >= 80:
            student["status"]="Pass"
        else:
            student["status"]="Fail"

with open("students.json","w",encoding="utf-8") as file:
    json.dump(students,file,indent=4,ensure_ascii=False)

# 26.
with open("greet.txt","r",encoding="utf-8") as file:
    lines=file.readlines()
    print(lines)
    print(len(lines))