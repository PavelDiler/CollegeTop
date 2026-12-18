def a(num):
    s = num.split()
    s.sort()
    s = list(map(int, s))
    return s

res = a("3 2 1")

print(*res)