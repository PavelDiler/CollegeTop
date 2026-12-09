from random import randint

lst1 = [randint(-10, 10) for i in range(20)]
lst2 = [randint(-10, 10) for b in range(20)]

a = lst1 + lst2
c = []
q = []
s = []

print(a)

print(list(set(a)))

print(list(set(lst1) & set(lst2)))

for j in lst1:
    if j not in lst2:
        c.append(j)
print(c)

for k in lst1:
    if k == min(lst1) or k == max(lst1):
        q.append(k)

for l in lst2:
    if l == min(lst2) or l == max(lst2):
        q.append(l)
print(q)