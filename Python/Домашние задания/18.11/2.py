def a(num):
    num = num.split()
    map(int, num)
    num.sort()
    return num 

s = a("3 2 1 ")

print(*s)