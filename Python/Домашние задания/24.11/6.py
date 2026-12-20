def q(a):
    for i in range(2, a - 1):
        if a % i == 0:
            return False
    return True
        
p = q(9)
print(p)