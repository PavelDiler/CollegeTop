import random

rand = [random.randint(-20, 30) for i in range(15)]
print(rand)

honlist = []
for x in rand:
    if x % 2 == 0:
        honlist.append(x)
print(honlist)

nhonlist = []
for b in rand:
    if b % 2 != 0:
        nhonlist.append(b)
print(nhonlist)

neglist = []
for g in rand:
    if g < 0:
        neglist.append(g)
print(neglist)

poslist = []
for v in rand:
    if v > 0:
        poslist.append(v)
print(poslist)
