num = [32, -21, 34, 56 , 14, -20, 43, 234, 523, 67, 87, 87, 3342, 322]

hon = [i for i in num if i % 2 == 0]
nhon = [i for i in num if i % 2 != 0]
neg = [i for i in num if i < 0]
pos = [i for i in num if i > 0]

print(hon, "\n",nhon, "\n", neg, "\n", pos)