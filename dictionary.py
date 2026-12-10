# # 1.
# person=dict(Name= "Abhishek",Age=18)
# print(person)
# person["Age"]=22
# person.update({"course":["python",{"marks":92}]})
# print(person)
# print(person["course"][1]["marks"])

# # 2.
# person={1:"Hello",True:"Hey",False:"hi",0:"there","Greetings":"Morning!"}
# print(person)

# # 3.
# student={"virat":18,"thala":7,"rohit":32}
# print(student["virat"])
# print(student.get("Virat","not Available"))

# # 4.
# print(student.pop("bretlee","Foreigners are not allowed"))


# # 5.
# dict={}
# i=0
# while i!=9:
#     a=input("Enter the name of the fruit: ")
#     if a in dict:
#         dict[a]+=1
#     else:
#         dict[a]=0
#     print("""
# If you want to stop Click 9
# If you want to continue Click Any digit
# """)
#     i=int(input("Enter your choice: "))

# print(dict)

# # 6.
# str="BatmanSuperman"
# dict={}
# for char in str:
#     if char in dict:
#         dict[char]+=1
#     else:
#         dict[char]=1
# print(dict)

# # 7.
# dict={}
# value=65
# count=1
# while value<=90:
#     dict[chr(value)]=count
#     value+=1
#     count+=1
# print(dict)

# # 8.
# str1="listten"
# str2="sillent"

# if len(str1)!=len(str2):
#     print("The strings are not an anagram")

# dict1={}
# dict2={}

# for char in str1:
#     if char in dict1:
#         dict1[char]+=1
#     else:
#         dict1[char]=1

# for char in str2:
#     if char in dict2:
#         dict2[char]+=1
#     else:
#         dict2[char]=1

# if dict1!=dict2:
#     print("The strings are not an anagram")
# else:
#     print("String1 and string2 are anagram")

# 9.
data={'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
output={}
for key,values in data.items():
    for name in values:
        if name not in output:
            output[name]=[]
        output[name].append(key)
for key,values in sorted(output.items()):
    print(f"{key}: {",".join(values)}")

# 10.
output={}
for key,values in data.items():
    for name in values:
        if name not in output:
            output[name]=key
        else:
            output[name]+=f", {key}"
for key,values in sorted(output.items()):
    print(f"{key}: {values}")