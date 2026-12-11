import glob as g,bisect as b
p=g.glob('/input/*')[0]
d=list(map(int,open(p).read().split()))
i=1
o=[]
for _ in range(d[0]):
 l=[]
 for x in d[i+1:i+1+d[i]]:
  j=b.bisect_left(l,x);l[j:j+1]=[x]
 i+=1+d[i];o+=str(len(l)),
open('/output/'+p[7:-3]+'.out','w').write('\n'.join(o)+'\n')
