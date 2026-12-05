f = open('python.txt')
# by default in read mode 
data = f.read()
print(data)
f.close()
t = open('python.txt','w')
str = 'I am learning file handling'
t.write(str)
p = open('python.txt','r')
data = p.read()
print(data)