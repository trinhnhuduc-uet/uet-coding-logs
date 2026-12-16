def process_scores(data):
  a=[]
  b=[]
  c=[]
  for i in data:
    a.append(list(i))
  for i in a:
    b.append(int(i[1]))
  tb=sum(b)/len(b)
  for i in a:
    if i[1]>=tb:
      c.append(i[0])
  return (float(f'{tb:.1f}'),tuple(c))
  
      
  

data = eval(input())
print(process_scores(data))