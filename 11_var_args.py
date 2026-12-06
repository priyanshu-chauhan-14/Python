# vaiable arguments accept any number of arguments 
# useful when creating flexible functions
# just add * before the parameter name 
# here *nums will becom a TUPLE in data type 
def sum(*nums):
    sum=0
    for x in nums:
        sum+=x
    return sum
print(f"Sum : {sum(2,3,3)}")

#regular parameters can be used with *args but they must be decalared before *args
def details(name,*marks):
    print(f"Name: {name}")
    print("Marks : ",end=" ")
    for x in marks:
        print(x,end=" ")
details("Priyanshu",90,90,90,90,99)


    