def process_scores(data):
  a=[]
  b=[]
  c=[]
  for i in data:
    a.append(i))
  for i in a:
    b.append(int(data[1]))
  tb=sum(b)/len(b)
  for i in a:
    if i[1]>=tb:
      c.append(data[0])
  return (f'{tb:.1f}',c)
  
      
  

data = eval(input())
print(process_scores(data))