import os
d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(d)[0];data=open(d+'/'+n,'rb').read();out=[]
for block in data.rstrip(b'\n').split(b'\n\n'):
 lines=block.split(b'\n');R=len(lines);C=len(lines[0])
 g=bytearray(b''.join(lines));s=g.index(83);e=g.index(69)
 dist=[-1]*(R*C);dist[s]=0;q=[s];head=0;ans=-1;W=35
 while head<len(q):
  u=q[head];head+=1
  if u==e:ans=dist[u];break
  du=dist[u]+1;r,c=divmod(u,C)
  if r>0:
   v=u-C
   if dist[v]<0 and g[v]!=W:dist[v]=du;q.append(v)
  if r<R-1:
   v=u+C
   if dist[v]<0 and g[v]!=W:dist[v]=du;q.append(v)
  if c>0:
   v=u-1
   if dist[v]<0 and g[v]!=W:dist[v]=du;q.append(v)
  if c<C-1:
   v=u+1
   if dist[v]<0 and g[v]!=W:dist[v]=du;q.append(v)
 out.append(str(ans))
open(o+'/'+n[:-3]+'.out','w').write('\n'.join(out))
