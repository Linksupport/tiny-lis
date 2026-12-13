import bisect,os
i,=os.listdir('/input/')
o=open('/output/'+i[:-2]+'out','w')
for i in[*open('/input/'+i)][2::2]:
 r=[]
 for i in map(int,i.split()):n=bisect.bisect(r,i-1);r[n:n+1]=i,
 print(len(r),file=o)
