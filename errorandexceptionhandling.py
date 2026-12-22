# # Exception Handling:- Its a mechanism for handling any exception without allowing any expected faliure.
# # 1.
# try:
#     num=int(input("Enter a number: "))
#     print(f"Output: {num*2}")
# except ValueError:
#     print("Please! Enter a Valid number")
# print("Program Finished")

# # 2.
# try:
#     print(10/0)
# except ZeroDivisionError as error:
#     print(error)

# # 3.
# try:
#     with open("greet.txt","r",encoding="utf-8") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("File not found in your storage")

# 4.
try:
    age=int(input("Enter your age: "))
    if age<0:
        raise ValueError("Age can't be negative")
    else:
        print(f"Your Age: {age}")
except Exception as error:
    print("Error: ",error)