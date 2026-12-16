def pal(n):
    if n < 0:
        return False

    return str(n) == str(n)[::-1]


print(pal(123321))
print(pal(421987))