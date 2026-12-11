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
 

