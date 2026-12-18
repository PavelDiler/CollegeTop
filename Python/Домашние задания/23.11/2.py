def a(st1, st2):
    s = st2[::-1]
    s1 = st1[::-1]
    if st1 == s or st2 == s1:
        return f"Это анаграммы: {st1} --> {st2}"
    
res = a("токв", "кот")

print(res)