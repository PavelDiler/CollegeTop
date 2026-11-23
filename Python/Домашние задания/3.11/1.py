num = [32, -21, 34, 56 , 14, -20, 43, 234, 523, 67, 87, 87, 3342, 322]

neg = 0
for negsum in num:
    if negsum < 0:
        neg += negsum
print(neg)

hon = 0
for honsumm in num:
    if honsumm % 2 == 0:
        hon += honsumm
print(hon)

odd = 0
for oddsumm in num:
    if oddsumm % 2 != 0:
        odd += oddsumm
print(odd)

ell3 = 1
for opell3 in range(len(num)):
    if opell3 % 3 == 0:
        ell3 *= num[opell3]
print(ell3)



i_min = num.index(min(num))
i_max = num.index(max(num))

if i_min > i_max:
    i_min, i_max = i_max, i_min

oppM = 1
for i in range(i_min + 1, i_max):
    oppM *= num[i]

print(oppM)



first = -1
last = -1

for summM in range(len(num)):
    if num[summM] > 0:
        if first == -1:
            first = summM
        last = summM

if first == -1 or first == last:
    s = 0
else:
    s = 0
    for summM in range(first + 1, last):
        s += num[summM]
print(s)