from bisect import*  # patience sorting piles: O(n log n) per case
from glob import*
p=glob('/input/*')[0]
a=map(int,open(p).read().split())
r=''
for _ in[0]*next(a):
 t=[]
 for x in[next(a)for _ in[0]*next(a)]:
  i=bisect_left(t,x);t[i:i+1]=[x]
 r+=f'{len(t)}\n'
open('/output/'+p[7:-2]+'out','w').write(r)
