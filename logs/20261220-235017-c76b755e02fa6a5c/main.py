a = input().split()
n, t = map(int, a) if len(a) == 2 else (int(a[0]), int(input()))

d = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if 1 <= t <= 12 and 1 <= n <= d[t]:
    print(sum(d[1:t]) + n)
else:
    print("invalid")
