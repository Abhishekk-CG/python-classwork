# count=0
# def counter_fun(n):
#     global count
#     count+=1
#     if count==5:
#         return count
#     return counter_fun(n+1)
# print(counter_fun(1))

# # 2.
# count=0
# def greet(msg,n):
#     global count
#     if count==n:
#         return
#     print(msg)
#     count+=1
#     greet(msg,n)
# greet("hello",4)

# # 3.
# def positive_even(n,count=2):
#     if count>n:
#         return
#     print(count)
#     positive_even(n,count+2)
# positive_even(10)
# positive_even(9)