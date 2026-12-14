from bisect import*
from glob import*
p,=glob('/input/*')
a=map(int,open(p).read().split())
w=open('/output/'+p[7:-2]+'out','w')
for _ in[0]*next(a):
 t=[]
 for x in[next(a)for _ in[0]*next(a)]:i=bisect_left(t,x);t[i:i+1]=[x]
 print(len(t),file=w)
