import json,os,sys
from urllib.request import Request,urlopen
Y=[];U=[];V=[];P=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)];M=[-1]*1024
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);Y.append(chr(97+f)+str(r+1));U.append(3*r+2*(1<f<6)+2*(2<r<5));V.append(2*(1<f<6 and 1<r<6))
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8 and(x+y)%2==0:
   t=x*4+(y-(x&1))//2;P[q][d]=t;x+=a;y+=b
   if 0<=x<8 and 0<=y<8:l=x*4+(y-(x&1))//2;J[q][d]=l;M[q*32+l]=t
X=[U[31-i] for i in range(32)]
def W(g,s):return(0,1,2,3)if g else((0,1)if s==0 else(2,3))
T={};K=[0]*128;H=[0]*1024;C=[0];D=[10000]
def I(n):
 while n:
  l=n&-n;yield l.bit_length()-1;n^=l
def F(e,o,k,q,g,p,s,v):
 u=e|o;a=0
 for d in W(g,s):
  m=P[q][d];l=J[q][d]
  if l<0 or(u>>l)&1 or not(o>>m)&1:continue
  a=1;f=(e^(1<<q))|(1<<l);h=o^(1<<m);j=k&~(1<<m)
  if g:j=(j^(1<<q))|(1<<l);F(f,h,j,l,1,p+(l,),s,v)
  elif(l>>2)==7*(1-s):v.append(p+(l,))
  else:F(f,h,j,l,0,p+(l,),s,v)
 if not a and len(p)>1:v.append(p)
def G(e,o,k,s):
 u=e|o;v=[];c=[]
 for q in I(e):
  g=(k>>q)&1;n=len(v);F(e,o,k,q,g,(q,),s,v)
  if len(v)==n:
   for z in W(g,s):
    t=P[q][z]
    if t>=0 and not(u>>t)&1:c.append((q,t))
 return(v,1)if v else(c,0)
def A(p,e,o,k,s):
 a,b=p[0],p[-1];f=(e^(1<<a))|(1<<b);h=o;j=k
 for i in range(len(p)-1):
  if abs((p[i+1]>>2)-(p[i]>>2))==2:
   m=M[p[i]*32+p[i+1]];h^=1<<m;j&=~(1<<m)
 if(k>>a)&1:j=(j^(1<<a))|(1<<b)
 elif(b>>2)==7*(1-s):j|=1<<b
 return f,h,j
def L(e,o,k,s):
 n=e.bit_count();t=o.bit_count();m=(e&k).bit_count();u=(o&k).bit_count()
 y=100*(n-m-t+u)+160*(m-u);z=y;Q=(U,X)[s];R=(U,X)[1-s]
 for q in I(e):z+=V[q] if(k>>q)&1 else Q[q]
 for q in I(o):z-=V[q] if(k>>q)&1 else R[q]
 return z+(24-n-t if y>0 else 0)
def O(v,k,s,t,y):
 w=[]
 for p in v:
  z=H[p[0]*32+p[-1]]
  for i in range(len(p)-1):
   if abs((p[i+1]>>2)-(p[i]>>2))==2:
    q=M[p[i]*32+p[i+1]];z+=100
  if p==t:z+=10000
  elif p==y:z+=500
  if not(k>>p[0])&1 and(p[-1]>>2)==7*(1-s):z+=200
  w.append((-z,p))
 w.sort();return[p for _,p in w]
def S(e,o,k,s,d,a,b,y):
 C[0]+=1
 if C[0]>D[0]:raise KeyError
 z=(e<<32)^o^(k*2654435761)^s;f=T.get(z);t=0
 if f and f[0]>=d:
  if f[2]==0:return f[1]
  if f[2]==1:a=max(a,f[1])
  else:b=min(b,f[1])
  if a>=b:return f[1]
  t=f[3]
 v,c=G(e,o,k,s)
 if not v:return -10000+y
 q=a;h=-10**9
 if d<=0:
  h=L(e,o,k,s)+3*len(v)
  if not c:return h
  if h>=b:return b
  if h>a:a=h
 v=O(v,k,s,t,K[y] if y<128 else 0);n=v[0]
 for i,p in enumerate(v):
  f1,h1,j=A(p,e,o,k,s)
  if i:r=-S(h1,f1,j,1-s,d-1,-a-1,-a,y+1)
  else:r=-S(h1,f1,j,1-s,d-1,-b,-a,y+1)
  if i and a<r<b:r=-S(h1,f1,j,1-s,d-1,-b,-a,y+1)
  if r>h:h,n=r,p
  if h>a:a=h
  if a>=b:
   if not c:
    if y<128:K[y]=p
    H[p[0]*32+p[-1]]+=d*d
   break
 if len(T)>300000:T.clear()
 if T.get(z,(0,))[0]<=d:T[z]=(d,h,0 if h>q and h<b else(1 if h>=b else 2),n)
 return h
def R(e,o,k,s,v):
 n=v[0]
 for d in range(1,40):
  try:
   w=[n]+[m for m in v if m!=n];x=-10**9;y=-10**9;g=n
   for i,p in enumerate(w):
    f1,h1,j=A(p,e,o,k,s)
    if i:r=-S(h1,f1,j,1-s,d-1,-y-1,-y,1)
    else:r=-S(h1,f1,j,1-s,d-1,-10**9,-y,1)
    if i and y<r:r=-S(h1,f1,j,1-s,d-1,-10**9,-y,1)
    if r>x:x,g=r,p
    if r>y:y=r
   n=g
  except KeyError:break
 return n
def p(t):
 f=t.split();a=b=c=0
 for i,ch in enumerate(f[0]):
  if ch in 'bB':a|=1<<i
  elif ch in 'wW':b|=1<<i
  if ch in 'BW':c|=1<<i
 s=0 if f[1]=='b' else 1
 if s:a,b=b,a
 return a,b,c,s
def n(z):return ''.join(Y[q] for q in z)
def h(t,l):
 try:
  e,o,k,s=p(t);v,a=G(e,o,k,s);m=[n(z) for z in v]
  if set(m)^set(l):return l[0]
  if len(v)==1:return m[0]
  w=(e|o).bit_count();D[0]=10000 if w>18 else 18000 if w>10 else 36000;C[0]=0
  return n(R(e,o,k,s,v))
 except Exception:return l[0]
def q(a,b):
 r=Request(u+a,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 with urlopen(r) as z:return json.load(z)
if __name__=='__main__':
 u=os.environ['MAKEFUN_ENV_URL']
 while 1:
  g=q('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':g=q('/move',{'game':g['game'],'move':h(g['position'],g['legal_moves'])})
