from glob import*
from bisect import*
p,=glob('/input/*')
a=open(p);next(a)
w=open('/output/'+p[7:-2]+'out','w')
for _ in a:
 t=[]
 for v in map(int,next(a).split()):t[(i:=bisect(t,v-1)):i+1]=v,
 print(len(t),file=w)