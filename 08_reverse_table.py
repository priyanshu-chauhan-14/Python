def table(m,n=10):
    if(n==1):
        print(m*n)
        return 
    print(m*n)
    return table(m,n-1)
table(5)
    