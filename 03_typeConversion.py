num = [1,2,3,4,5,6]
name = "Palak"

list_name = list(name)
print(list_name)

set_var = {"om","aakash","ram"};
list_var = list(set_var)
print(list_var)

list_var1 = [("name","ram"),("age",20)]
dict_var1 = dict(list_var1)
print(dict_var1)
num =10.5

num1 = int(num)
print(num1)


dict1 = {
    'name': 'ram', 
    'age': 20,
    'id' : 1122,
    "email" : "axy@gmail.com"
    }
list_var2 = list(dict1)
print(list_var2)

#  Converted dictionary into List using Membership method
list3 = []
for key in dict1:
    list3.append(key)
    list3.append(dict1[key])
print(list3)

# converted Dictionary into list using loops Using .items() 
list4=[]
print(dict1)
for key,value in dict1.items():
    list4.append(key)
    list4.append(value)
print(list4)