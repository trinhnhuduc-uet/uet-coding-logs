def sum_scores_by_course(records):
  a=[]
  n=0
  b={}
  for i in range(0,len(a)):
    if a[i] not in b:
      course=a[i]
      score=a[i+1]
      b[course]=score
    else:
      b[course]=b[course]+score
  return b
  return None
a=list(input().split())
print(sum_score_by_course(records))