def sum_scores_by_course(records):
  a=[]
  n=0
  b={}
  for i in range(0,len(a),2):
    if a[i] not in b:
      course=a[i]
      score=a[i+1]
      b[course]=score
  return b
  return None
a=list(map(int,input().split()))
print(b)