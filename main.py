from glob import*;from bisect import*
f,=glob('/input/*');w=open('/output/'+f[7:-2]+'out','w')
for v in[*open(f)][2::2]:
 u=[]
 for x in map(int,v.split()):j=bisect_left(u,x);u[j:j+1]=x,
 print(len(u),file=w)
