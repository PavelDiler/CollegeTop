import random

rand = [random.randint(-20, 30) for i in range(15)]
print(rand)

neg = 0
for b in (rand):
    if b < 0:
        neg += b
print(neg)

hon = 0
for g in (rand):
    if g % 2 == 0:
        hon += g
print(hon)

nhon = 0
for n in (rand):
    if g % 2 != 0:
        nhon += n
print(nhon)

inx = 1
for h in range(len(rand)):
    if h % 3 == 0:
        inx *= rand[h]
print(inx)

mine = min(rand)
maxe = max(rand)

minidx = rand.index(mine)
maxidx = rand.index(maxe)    

start = min(minidx, maxidx) + 1 
end = max(minidx, maxidx)

prod = 1

for k in rand[start:end]:
    prod *= k
print(prod)

pind = [l for l, m in enumerate(rand) if m > 0]

if len(pind) >= 2:
    first = pind[0]
    last = pind[-1]
    sumbet = sum(rand[first + 1 : last])
else:
    sumbet = 0

print(sumbet)