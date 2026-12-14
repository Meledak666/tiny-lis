import bisect,glob
p=glob.glob('/input/*')[0]
a=map(int,open(p).read().split());o=''
for _ in[0]*next(a):
 t=[]
 for x in[next(a)for _ in[0]*next(a)]:t[(i:=bisect.bisect_left(t,x)):i+1]=x,
 o+='%d\n'%len(t)
open(p.replace('in','out'),'w').write(o)