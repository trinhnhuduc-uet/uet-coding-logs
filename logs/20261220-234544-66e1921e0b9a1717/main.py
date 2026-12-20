def nhap():
    try:
        return [int(x) for x in input().split()]
    except EOFError:
        return []


a, b = nhap(), nhap()
asc = (a[0] < a[-1]) if len(a) > 1 and a[0] != a[-1] else (b[0] < b[-1] if len(b) > 1 and b[0] != b[-1] else True)

res, i, j = [], 0, 0
while i < len(a) and j < len(b):
    if (a[i] <= b[j]) if asc else (a[i] >= b[j]):
        res.append(a[i]); i += 1
    else:
        res.append(b[j]); j += 1

print(*(res + a[i:] + b[j:]))