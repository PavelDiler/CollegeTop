def q(a, b):
    s = 0
    for i in range(a, b + 1):
        s += i
    return s

p = q(1, 5)

print(p)
        