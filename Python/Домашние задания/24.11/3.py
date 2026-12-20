def q (a, b, c):
    if b == "горизонтальное":
        print(a * c)
        
    elif b == "вертикальное":
        for i in range(a ):
            print(c)
        
res = q(3, "вертикальное", "*")     
print(res)