def q(a):
    g = str(a)

    f = int(g[0]) + int(g[1]) + int(g[2])
    s = int(g[3]) + int(g[4]) + int(g[5])

    return f == s


print(q(123420)) 
