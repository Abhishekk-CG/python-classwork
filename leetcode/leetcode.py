# # 1.
# n=int(input("Enter your number: "))
# if n==0:
#     binary="0"
# else:
#     binary=""
#     while n>0:
#         remainder=n%2
#         binary=str(remainder)+binary
#         n=n//2
# print(f"{n} in Binary is written: {binary}")

# # 2.
# def fibonacci(n):
#     if n <= 1:
#         return n
#     return fibonacci(n - 1) + fibonacci(n - 2)
# print(fibonacci(6))

# # 3.
# candies = [2,3,5,1,3]
# extraCandies = 3
# result=[]
# for candy in candies:
#     total=candy+extraCandies
#     new=sorted(candies)
#     if total>=new[-1]:
#         result.append(True)
#     else:
#         result.append(False)
# print(result)

# # 1929.
# nums = [1,2,1]
# n=len(nums)
# for i in range(n):
#     nums.append(nums[i])
# print(nums)

# nums.extend(nums)
# print(nums)

# numbers = [30, 10, 20, 10]
# new=numbers.copy()
# new[0]=50
# print(numbers)

# # 1920
# nums = [0,2,1,5,3,4]
# result=[]
# for num in nums:
#     result.append(nums[num])
# print(result)

# # 1662
# word1 = ["ab", "c"]
# word2 = ["a", "bc"]
# first=""
# second=""
# for word in word1:
#     first+=word
# for text2 in word2:
#     second+=text2
# if first==second:
#     print(True)
# else:
#     print(False)

# # 1512.
# nums = [8,1,2,2,3]
# result=[]
# for num in nums:
#     count=0
#     for numb in nums:
#         if num > numb:
#             count += 1
#     result.append(count)
# print(result)

# # 1470
# nums = [2,5,1,3,4,7]
# n=3
# i=0
# result=[]
# while i!=n:
#     result.append(nums[i])
#     result.append(nums[i+n])
#     i+=1
# print(result)

# # 1773.
# items = [
#     ["phone","blue","pixel"],
#     ["computer","silver","lenovo"],
#     ["phone","silver","iphone"]
#     ]
# ruleKey = "color" 
# ruleValue = "silver"

# keys=["type","color","name"]
# count=0
# results=[]

# for item in items:
#     obj=dict(zip(keys,item))
#     results.append(obj)

# for result in results:
#     for key,value in result.items():
#         if key==ruleKey and value==ruleValue:
#             count+=1
# print(count)

# # Another solution:-
# index={"type":0,"color":1,"name":2}[ruleKey]
# count=0
# for item in items:
#     if item[index]==ruleValue:
#         count+=1
# print(count)

# # 383.
# ransomNote = "aa"
# magazine = "ab"

# result=""
# output=""
# for text in ransomNote:
#     result+=text
#     if result in magazine:
#         output=True
#     else:
#         output=False
# print(output)

# # 387.
# s = "leetcode"
# list=[]
# index={}
# for text in s:
#     if text not in index:
#         index[text]=1
#     else:
#         index[text]+=1
# for ch, count in index.items():
#     if count==1:
#         print(s.index(ch))
# else:
#     print(-1)

# # 389.
# s = "abcd" 
# t = "abcde"
# result=""
# dict={}

# for char in t:
#     if char not in s:
#         dict[char]=1
#     else:
#         dict[char]+=1

# for char

# # 1732.
# gain = [-5,1,5,0,-7]
# result=[0]
# i=0
# for step in gain:
#     value=step+result[i]
#     result.append(value)
#     i+=1 
# print(max(result))

# # 1413
# nums = [-3,2,-3,4,2]
# list=[0]
# i=0
# for num in nums:
#     list.append(list[i]+num)
#     i+=1
# lowest=min(list)
# if lowest<0:
#     print((-1*lowest)+1)
# else:
#     print(lowest+1)

# # 1389.
# nums = [0,1,2,3,4]
# index= [0,1,2,2,1]
# target=[]
# for i in range(len(index)):
#     target.insert(index[i],nums[i])
# print(target)

# # 1299.
# arr=[17,18,5,4,6,1]
# result=[]
# n=len(arr)
# for i in range(n-1):
#     arr=arr[1:]
#     result.insert(i,max(arr))
# result.append(-1)
# print(result)

# # 66.
# digits = [1,2,3]
# result=0
# for digit in digits:
#     result*=10
#     result+=digit
# result+=1
# output=[]
# for text in str(result):
#     output.append(text)
# print(output)

# # 14.
# strs = ["flower","flow","flight"]
# result=strs[0]
# for i in range(1,len(strs)):
#     while not strs[i].startswith(result):
#         result=result[:-1]
# print(result)

# 13.
# roman = {'I': 1,'V': 5,'X': 10,'L': 50,'C': 100,'D': 500,'M': 1000}
# total=0
# s="III"
# for i in range(len(s)):
#     curr=roman[s[i]]
#     if i<len(s)-1:
#         naxt=roman[s[i+1]]
#         if curr<naxt:
#             total-=curr
#         else:
#             total+=curr
#     else:
#         total+=curr
# print(total)

# # 28.
# haystack = "sadbutsad"
# needle = "sad"

# if needle in haystack:
#     print(haystack.find(needle))

# # 27.
# nums = [3,2,2,3] 
# val = 3
# count=len(nums)
# for i in range(len(nums)):
#     if val==nums[i]:
#         count-=1
#         nums[i]="_"
# print(nums)
# print(count)

# # 28.
# nums1 = [4,9,5]
# nums2 = [9,4,9,8,4]
# result=[]
# for num in nums1:
#     if num in nums2:
#         if num not in result:
#             result.append(num)
# print(result)

# # 392.
# s = "abd"
# t = "ahbgdccc"
# dict1={}
# dict2={}

# for text in s:
#     if text not in dict1:
#         dict1[text]=1
#     else:
#         dict1[text]+=1

# for text in t:
#     if text not in dict2:
#         dict2[text]=1
#     else:
#         dict2[text]+=1

# for key,value in dict1.items():
#     if key in dict2.keys():
#         if dict1[key] <= dict2[key]:
#             result=True
#     else:
#         result=False
# print(result)

# # 258.
# num=119
# output=0
# while num!=0:
#     output+=num%10
#     num=num//10
#     if num==0 and output>9:
#         num=output
#         output=0
# print(output)
