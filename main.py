import os,json
from urllib.request import Request,urlopen
D=[]
for i in range(32):
 r,c=i//4,i%4;f=2*c+(r%2==0)
 D.append([(x*4+(y-(x%2==0))//2,u*4+(v-(u%2==0))//2 if 0<=u<8 and 0<=v<8 else-1,a)for a in(-1,1)for b in(-1,1)for x,y,u,v in[(r+a,f+b,r+2*a,f+2*b)]if 0<=x<8 and 0<=y<8])
def n(i):return chr(97+2*(i%4)+(i//4%2==0))+str(8-i//4)
def q(s):
 f=ord(s[0])-97;r=8-int(s[1]);return r*4+(f-(r%2==0))//2
def S(p):return''.join(n(i)for i in p)
def A(b,p):
 d=b[:];v=d[p[0]];d[p[0]]=0
 for a,c in zip(p,p[1:]):
  ra,rc=a//4,c//4
  if abs(rc-ra)==2:
   d[[j for j,k,_ in D[a]if k==c][0]]=0
 d[p[-1]]=v;r=p[-1]//4
 if v==1 and r==0:d[p[-1]]=2
 if v==-1 and r==7:d[p[-1]]=-2
 return d
def C(b,i,p,t,o):
 f=0
 for j,k,a in D[i]:
  if k>=0 and b[j]*p<0 and b[k]==0:
   f=1;d=b[:];d[j]=0;d[i]=0;d[k]=p;r=k//4
   if(p==1 and r==0)or(p==-1 and r==7):d[k]=2*p;o.append(t+[k])
   else:C(d,k,p,t+[k],o)
 if not f and len(t)>1:o.append(t)
def G(b,s):
 c=[];u=[]
 for i,p in enumerate(b):
  if p*s>0:
   C(b,i,p,[i],c)
   for j,k,a in D[i]:
    if b[j]==0 and(abs(p)==2 or a==-s):u.append((i,j))
 return c or u
W=[142,136,130,128,122,112,106,106];K=[300,300,306,306,306,306,300,300]
def E(b):
 s=0
 for i,p in enumerate(b):
  if p:
   r=i//4;s+=W[r]if p==1 else-W[7-r] if p==-1 else K[r] if p==2 else-K[r]
 return s
B=ValueError
N=[0];T={};L=15000
def Q(b,s,a,e,p):
 N[0]+=1
 if N[0]>L:raise B
 v=E(b)*s
 if v>=e:return e
 a=max(a,v);m=G(b,s)
 if not m:return-9999+p
 if abs(m[0][1]//4-m[0][0]//4)!=2:return a
 m.sort(key=lambda x:-len(x))
 for x in m:
  v=-Q(A(b,x),-s,-e,-a,p+1)
  if v>a:a=v
  if a>=e:break
 return a
def F(b,s,d,a,e,p):
 N[0]+=1
 if N[0]>L:raise B
 if d<=0:return Q(b,s,a,e,p)
 o=a;k=(tuple(b),s);t=T.get(k)
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  if t[1]==1 and t[2]>=e:return t[2]
  if t[1]==2 and t[2]<=a:return t[2]
 m=G(b,s)
 if not m:return-9999+p
 if t and t[3]is not None:m.sort(key=lambda x:(x!=t[3],-len(x),x))
 else:m.sort(key=lambda x:(-len(x),x))
 g=-10**9;h=m[0]
 for x in m:
  v=-F(A(b,x),-s,d-1,-e,-a,p+1)
  if v>g:g,h=v,x
  if g>a:a=g
  if a>=e:break
 if len(T)<60000:T[k]=(d,1 if g>=e else(2 if g<=o else 0),g,h)
 return g
def M(b,s):
 N[0]=0;m=G(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 h=m[0]
 for d in(2,4,6,8,10):
  try:
   m.sort(key=lambda x:(-len(x),x));g=-10**9;a=-10**9;u=h
   for x in m:
    v=-F(A(b,x),-s,d-1,-10**9,-a,1)
    if v>g:g,u=v,x
    if v>a:a=v
   h=u
  except B:break
 return h
def J(u,d):
 try:
  r=urlopen(Request(u,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'}),timeout=10);return json.loads(r.read()or b'{}')
 except Exception:return None
def Y(p):
 f=p.split();b=[0]*32;m={'b':1,'B':2,'w':-1,'W':-2}
 for i,c in enumerate(f[0]):b[(7-i//4)*4+i%4]=m.get(c,0)
 return b,1 if f[1]=='b'else-1
def main():
 u=os.environ.get('MAKEFUN_ENV_URL')
 if not u:return
 e=0
 while 1:
  z=J(u+'/game',{})
  if not z:
   e+=1
   if e>9:return
   continue
  e=0
  if z.get('status')=='done':break
  while z.get('status')=='your_move':
   p=z.get('position')
   if not p:break
   b,s=Y(p);v=M(b,s)
   if v is None:
    z=J(u+'/resign',{'game':z.get('game')});break
   ms=S(v);lm=z.get('legal_moves')
   if lm and ms not in lm:ms=lm[0]
   z=J(u+'/move',{'game':z.get('game'),'move':ms})
   if not z:break
if __name__=='__main__':main()
