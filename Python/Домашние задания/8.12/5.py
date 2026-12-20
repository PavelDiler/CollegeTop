d = {"a": 10, "b": 25, "c": 7}

a = max(d, key=d.get)

print(a)