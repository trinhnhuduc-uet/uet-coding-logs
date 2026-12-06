def Max_Of_Two(a: int, b: int) -> int:
    if a>b:
      return a
    elif b>a:
      return b


a, b = map(int, input().split())
print(Max_Of_Two(a, b))