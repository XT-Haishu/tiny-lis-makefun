from glob import*
from bisect import*
f,=glob('/input/*')
a=open(f);next(a);o=[]
for n in a:
 t=[]
 for x in map(int,next(a).split()):t[(i:=bisect_left(t,x)):i+1]=x,
 o+=str(len(t)),
open('/output/'+f[7:-2]+'out','w').write('\n'.join(o))