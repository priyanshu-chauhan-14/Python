def greet():
    print("Hello")
x=greet #stored  the object refence 
y=greet()
print(x) #shows where the refence where the object is stored 
print(y) # prints NONE because the function does not return anything implicitly
