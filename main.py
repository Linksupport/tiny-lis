import bisect,os
i,=os.listdir('/input/')
b=open('/output/'+i[:-2]+'out','w')
for i in[*open('/input/'+i)][2::2]:
 t=[]
 for i in map(int,i.split()):n=bisect.bisect(t,i-1);t[n:n+1]=i,
 print(len(t),file=b)
