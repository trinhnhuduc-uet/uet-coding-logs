def process_scores(data):
  a=[]
  for i in data:
    a.append(list(i))
  print(a)
  

data = eval(input())
print(process_scores(data))