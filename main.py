import os
from bisect import*
d=os.listdir('/input')[0]
i=map(int,open('/input/'+d).read().split())
f=open('/output/'+d[:-2]+'out','w')
for _ in[0]*next(i):
 a=[]
 n=next(i)
 while n:
  n-=1;j=bisect_left(a,x:=next(i));a[j:j+1]=x,
 print(len(a),file=f)
