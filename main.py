import json,os,sys,urllib.request as w,urllib.error as v
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
def p(a,b):
 q=w.Request(U+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with w.urlopen(q)as r:return json.load(r)
 except v.HTTPError as x:sys.exit(f"{a}: HTTP {x.code} {x.read().decode(errors='replace')}")
N=[];R=[];F=[];S=[];P=[];K=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;R+=[r];F+=[f];S+=["abcdefgh"[f]+str(r+1)];n=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;n+=[x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else -1]
 N+=[n];P+=[3*r+(4 if 2<=f<=5 else 0)+(4 if r==0 else 0)];K+=[3 if 2<=f<=5 else 0]
I={s:i for i,s in enumerate(S)}
def o(q):return 0 if q<3 else 1
def m(a,b):
 r=(R[a]+R[b])//2;f=(F[a]+F[b])//2;return r*4+(f-r%2)//2
def pm(x):
 t=tuple(I[x[i:i+2]]for i in range(0,len(x),2));return(t,tuple(m(a,b)for a,b in zip(t,t[1:])if abs(R[a]-R[b])==2))
def ms(t):return "".join(S[i]for i in t[0])
def jp(B,i,s,t,c,z):
 q=B[i];d=range(4)if q in(2,4)else((0,1)if s==0 else(2,3));f=0
 for a in d:
  x=N[i][a]
  if x<0:continue
  y=B[x]
  if y and o(y)!=s:
   l=N[x][a]
   if l>=0 and B[l]==0:
    f=1;C=B[:];C[x]=0;C[i]=0;C[l]=q
    if(q==1 and R[l]==7)or(q==3 and R[l]==0):z.append((tuple(t+[l]),tuple(c+[x])))
    else:jp(C,l,s,t+[l],c+[x],z)
 if not f and len(t)>1:z.append((tuple(t),tuple(c)))
def g(B,s):
 z=[]
 for i,q in enumerate(B):
  if q and o(q)==s:jp(B,i,s,[i],[],z)
 if z:return z
 z=[]
 for i,q in enumerate(B):
  if q and o(q)==s:
   for a in(range(4)if q in(2,4)else((0,1)if s==0 else(2,3))):
    j=N[i][a]
    if j>=0 and B[j]==0:z.append(((i,j),()))
 return z
def ap(B,t):
 X=B[:];q=X[t[0][0]];X[t[0][0]]=0
 for x in t[1]:X[x]=0
 if q==1 and R[t[0][-1]]==7:q=2
 if q==3 and R[t[0][-1]]==0:q=4
 X[t[0][-1]]=q;return X
def ev(B):
 t=0
 for i,q in enumerate(B):
  if q==1:t+=100+P[i]
  elif q==2:t+=130+K[i]
  elif q==3:t-=100+P[31-i]
  elif q==4:t-=130+K[31-i]
 return t
class A(Exception):pass
class E:
 def __init__(s):s.n=0;s.t={}
 def od(s,B,t):
  v=0
  for x in t[1]:v+=12+(3 if B[x]in(2,4)else 0)
  q=B[t[0][0]]
  if(q==1 and R[t[0][-1]]==7)or(q==3 and R[t[0][-1]]==0):v+=9
  return -v
 def sr(s,B,w,d,a,b,n):
  s.n+=1
  if s.n>30000:raise A
  if n>=40:return 0
  k=(tuple(B),w,n);y=s.t.get(k);m=0
  if y and y[0]>=d:
   if y[2]==0:return y[1]
   if y[2]==1:a=max(a,y[1])
   else:b=min(b,y[1])
   if a>=b:return y[1]
   m=y[3]
  if d<=0:
   z=ev(B)if w==0 else-ev(B);z+=5
   if z>=b:return z
   if z>a:a=z
   c=[]
   for i,q in enumerate(B):
    if q and o(q)==w:jp(B,i,w,[i],[],c)
   if not c:return z if g(B,w)else-10000
   c.sort(key=lambda t:(t!=m,s.od(B,t)))
   for t in c:
    z=-s.sr(ap(B,t),1-w,-1,-b,-a,0)
    if z>=b:return z
    if z>a:a=z
   return a
  M=g(B,w)
  if not M:return -10000-d
  M.sort(key=lambda t:(t!=m,s.od(B,t)));V=-10**9;G=a;H=b;T=M[0]
  for t in M:
   z=-s.sr(ap(B,t),1-w,d-1,-b,-a,0 if t[1]else n+1)
   if z>V:V=z;T=t
   if V>a:a=V
   if a>=b:break
  s.t[k]=(d,V,0 if G<V<H else(1 if V>=H else 2),T);return V
 def ch(s,B,w,L,n):
  if len(L)==1:return L[0]
  s.t={};s.n=0;B0=L[0]
  for d in(2,4,6,8):
   try:
    z=[];a=-10**9
    for t in sorted(L,key=lambda t:(t!=B0,s.od(B,t))):
     x=-s.sr(ap(B,t),1-w,d-1,-10**9,-a,0 if t[1]else n+1);z.append((x,t))
     if x>a:a=x
    z.sort(key=lambda x:-x[0]);B0=z[0][1]
   except A:break
  return B0
def bp(z):
 f=z.split();B=[0]*32;M={".":0,"b":1,"B":2,"w":3,"W":4}
 for i,c in enumerate(f[0]):B[i]=M[c]
 return B,0 if f[1]=="b"else 1,int(f[2])
def ch2(z,L):
 B,w,n=bp(z);e=E();return ms(e.ch(B,w,[pm(x)for x in L],n))
if __name__=="__main__":
 while True:
  a=p("/game",{})
  if a["status"]=="done":break
  while a["status"]=="your_move":
   a=p("/move",{"game":a["game"],"move":ch2(a["position"],a["legal_moves"])})
  print(f"game {a['game']}: {a['outcome']} by {a['reason']}",file=sys.stderr)
 print(f"done: {a.get('wins')} won, {a.get('draws')} drawn, {a.get('losses')} lost",file=sys.stderr)
