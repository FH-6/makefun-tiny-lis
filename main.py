from glob import*
from bisect import*
p,=glob('/input/*')
f=open('/out'+p[3:-2]+'out','w')
for s in[*open(p)][2::2]:
 t=[]
 for x in map(int,s.split()):t[(i:=bisect(t,x-1)):i+1]=x,
 print(len(t),file=f)
