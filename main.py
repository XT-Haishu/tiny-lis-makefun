from glob import*
from bisect import*
p,=glob('/input/*')
a=open(p);next(a);o=[]
for n in a:
 t=[]
 for v in map(int,next(a).split()):t[(i:=bisect_left(t,v)):i+1]=v,
 o+=str(len(t)),
open('/output/'+p[7:-2]+'out','w').write('\n'.join(o))