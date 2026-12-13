from glob import*;from bisect import*
f,=glob('/input/*');w=open('/output/'+f[7:-2]+'out','w')
for v in[*open(f)][2::2]:
 t=[]
 for x in map(int,v.split()):j=bisect_left(t,x);t[j:j+1]=x,
 print(len(t),file=w)
