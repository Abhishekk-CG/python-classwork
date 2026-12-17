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

# 1512.
nums = [8,1,2,2,3]
result=[]
for num in nums:
    count=0
    for numb in nums:
        if num > numb:
            count += 1
    result.append(count)
print(result)
