# # 1.
# numbers = {10, 20, 30}
# numbers.add(40)
# print(numbers)
# numbers.update([88])
# print(numbers)
# numbers.remove(10)
# print(numbers)
# numbers.discard(20)
# print(numbers)
# numbers.pop()
# print(numbers)
# numbers.clear()
# print(numbers)

# # 2.
# set1={1,2,3,4,5,6,7,8}
# set2={1,3,4,5,6,7,8,9}
# set3=set()
# for i in range(len(set1)):
#     set3.add(set1.pop()*set2.pop())
# print(set3)

# # 3.
# n=int(input("Enter a number: "))
# if n<=1:
#     prime=False
# else:
#     i=2
#     prime=True
#     while i<=n//2:
#         if n%i==0:
#             prime=False
#         i+=1
# print(f"Prime: {prime}")