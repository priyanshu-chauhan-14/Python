def table(n,m=1):
    if m==10:
        print(n*m)
        return
    print(n*m)
    return table(n,m+1)
table(5)
