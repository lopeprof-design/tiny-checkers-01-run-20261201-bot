import json,os,sys
from urllib.request import Request,urlopen
from urllib.error import HTTPError
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
G=6000
M=100000
R=[i//4 for i in range(32)]
C=[(i%4)*2+(i//4)%2 for i in range(32)]
BS,WS,KS,BJ,WJ,KJ=[],[],[],[],[],[]
for s in range(32):
 a,b,c,d,e,f=[],[],[],[],[],[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r,g=R[s]+dr,C[s]+df
  if 0<=r<8 and 0<=g<8:
   t=r*4+g//2;(a if dr>0 else b).append(t);c.append(t)
  r,g=R[s]+2*dr,C[s]+2*df
  if 0<=r<8 and 0<=g<8:
   m=(R[s]+dr)*4+(C[s]+df)//2;(d if dr>0 else e).append((m,r*4+g//2));f.append((m,r*4+g//2))
 BS.append(tuple(a));WS.append(tuple(b));KS.append(tuple(c));BJ.append(tuple(d));WJ.append(tuple(e));KJ.append(tuple(f))
A=tuple(R[i]*6+min(C[i],7-C[i])*2 for i in range(32))
B=tuple(min(C[i],7-C[i])*4+min(R[i],7-R[i])*2 for i in range(32))
V=(0,100,170,100,170)
class X(Exception):pass
N=[0];T=[0];D={};K={};H={}
def c(b,s,y,o,k,v):
 p=b[s];j=BJ[s] if p==1 else WJ[s] if p==3 else KJ[s];w=[]
 for m,t in j:
  if b[t]==0 and b[m] and(b[m]<=2)!=(y==0):
   n=b[:];n[m]=0;n[s]=0;n[t]=p;u=v+V[b[m]];q=o*32+t;z=k|(1<<m)
   if p%2 and(R[t]==7 if y==0 else R[t]==0):w.append((u+40,q,z))
   else:
    r=c(n,t,y,q,z,u);w+=r if r else[(u,q,z)]
 return w
def g(b,y):
 m=[];w=[]
 for s in range(32):
  p=b[s]
  if p and(p<=2)==(y==0):
   if p==1:j,d=BJ[s],BS[s]
   elif p==3:j,d=WJ[s],WS[s]
   else:j,d=KJ[s],KS[s]
   h=0
   for x,t in j:
    if b[t]==0 and b[x] and(b[x]<=2)!=(y==0):h=1;break
   if h:m+=c(b,s,y,32+s,0,0)
   elif not m:
    for t in d:
     if b[t]==0:
      v=40 if p%2 and(R[t]==7 if y==0 else R[t]==0) else 0
      w.append((v,1024+32*s+t,0))
 return m if m else w
def a(b,v,y):
 _,o,k=v;q=[]
 while o>1:q.append(o&31);o>>=5
 q.reverse();n=b[:];p=n[q[0]];z=k
 while z:
  l=z&-z;n[l.bit_length()-1]=0;z^=l
 n[q[0]]=0;L=q[-1]
 if p%2 and(R[L]==7 if y==0 else R[L]==0):p+=1
 n[L]=p;return n
def e(b,y):
 s=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=100+A[i];n+=1
  elif p==3:s-=100+A[31-i];n+=1
  elif p==2:s+=170+B[i];n+=1
  elif p==4:s-=170+B[i];n+=1
 if n<12:s=s*(100+(12-n)*4)//100
 return s if y==0 else -s
def s(b,y,d,l,u,f):
 N[0]+=1;T[0]+=1
 if N[0]>G:raise X
 k=(bytes(b),y);z=D.get(k);t=None
 if z and z[0]>=d:
  F,v,t=z[1],z[2],z[3]
  if F==0:return v
  if F==1:l=max(l,v)
  else:u=min(u,v)
  if l>=u:return v
 m=g(b,y)
 if not m:return -M+f
 if d<=0 and not m[0][2]:return e(b,y)
 if d<=-8:return e(b,y)
 m.sort(key=lambda x:x[0]*1000000+(10000000 if K.get(f)==x else 0)+(0 if x[2] else H.get((y,x[1]),0)),reverse=True)
 if t is not None and t in m:m.remove(t);m.insert(0,t)
 B=-M;w=m[0];A=l
 for v in m:
  x=-s(a(b,v,y),1-y,d-1,-u,-A,f+1)
  if x>B:B,w=x,v
  if B>A:A=B
  if A>=u:
   if not v[2]:K[f]=v;H[(y,v[1])]=H.get((y,v[1]),0)+d*d
   break
 D[k]=(d,2 if B<=l else 1 if B>=u else 0,B,w)
 return B
def q(n):return (ord(n[1])-49)*4+(ord(n[0])-97)//2
def p(v):
 s=[q(v[i:i+2]) for i in range(0,len(v),2)];o=1;k=0
 for x in s:o=o*32+x
 for x,y in zip(s,s[1:]):
  if abs(R[y]-R[x])==2:k|=1<<((R[x]+R[y])//2*4+(C[x]+C[y])//2//2)
 return(0,o,k)
def h(b,y,L):
 global G
 if len(L)==1:return L[0]
 G=6000 if T[0]<5000000 else 2500
 r=[(p(v),v) for v in L];o=list(range(len(r)));B=L[0]
 for d in range(1,13):
  N[0]=0
  try:
   z=[]
   for i in o:
    v,w=r[i];z.append((-s(a(b,v,y),1-y,d-1,-M,M,1),i))
   z.sort(key=lambda x:-x[0]);o=[i for _,i in z];B=r[o[0]][1]
  except X:break
 return B
def P(p,y):
 q=Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urlopen(q) as r:return json.load(r)
def o(t):return [{".":0,"b":1,"B":2,"w":3,"W":4}[c] for c in t.split()[0]]
while True:
 J=P("/game",{})
 if J["status"]=="done":break
 while J["status"]=="your_move":
  y=0 if J["colour"]=="black" else 1
  try:v=h(o(J["position"]),y,J["legal_moves"])
  except Exception:v=J["legal_moves"][0]
  try:J=P("/move",{"game":J["game"],"move":v})
  except HTTPError:J=P("/move",{"game":J["game"],"move":J["legal_moves"][0]})
