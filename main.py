import bisect,os
i,=os.listdir('/input/')
o=open('/output/'+i[:-2]+'out','w')
for i in[*open('/input/'+i)][2::2]:
 l=[]
 for i in map(int,i.split()):n=bisect.bisect(l,i-1);l[n:n+1]=i,
 print(len(l),file=o)
