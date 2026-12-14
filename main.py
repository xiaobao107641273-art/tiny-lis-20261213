from bisect import*
from glob import*
q,=glob('/input/*')
a=map(int,open(q).read().split())
w=open('/output/'+q[7:-2]+'out','w')
for _ in[0]*next(a):
 t=[]
 for y in[next(a)for _ in[0]*next(a)]:i=bisect_left(t,y);t[i:i+1]=[y]
 print(len(t),file=w)
