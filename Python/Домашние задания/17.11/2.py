def a (a, b):
    l = []
    for i in range(a, b + 1):
        if i % 2 == 0:
            l.append(i)  
    return l
    
s = a(1, 10)
print(*s)