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

# 9.
nums = [4,1,2,1,2]
for i in range(len(nums)):
    count=nums.count(nums[i])
    if count==1:
        print(nums[i])