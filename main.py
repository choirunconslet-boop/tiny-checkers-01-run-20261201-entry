import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh"
R=[i//4 for i in range(32)]
L=[(i%4)*2+R[i]%2 for i in range(32)]
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for i in range(32):
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  a,b=R[i]+dr,L[i]+df
  if 0<=a<8 and 0<=b<8 and(a+b)%2==0:S[i][d]=a*4+b//2
  a,b=R[i]+2*dr,L[i]+2*df
  if 0<=a<8 and 0<=b<8 and(a+b)%2==0:J[i][d]=a*4+b//2
D={1:(0,1),-1:(2,3),2:range(4),-2:range(4)}
P=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
G=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
TT={}
H={}
KL=[[(0,0)]*2 for _ in range(64)]
ND=[0]
BUD=18000
class O(Exception):pass
def cp(b,s,i,p,t):
 o=[]
 for d in D[p]:
  m=S[i][d];n=J[i][d]
  if m<0 or n<0 or b[m]*s>=0 or b[n]:continue
  v=b[m];b[m]=0;b[i]=0;b[n]=p
  if(p==1 and n>27)or(p==-1 and n<4):o.append(t+(n,))
  else:
   z=cp(b,s,n,p,t+(n,));o+=z if z else[t+(n,)]
  b[m]=v;b[i]=p;b[n]=0
 return o
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=cp(b,s,i,p,(i,))
 if c:return c
 q=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in D[p]:
    n=S[i][d]
    if n>=0 and not b[n]:q.append((i,n))
 return q
def ev(b,s):
 m=p=n=0
 for i,x in enumerate(b):
  if x==1:m+=100;p+=P[i];n+=1
  elif x==2:m+=130;p+=G[i];n+=1
  elif x==-1:m-=100;p-=P[31-i];n+=1
  elif x==-2:m-=130;p-=G[31-i];n+=1
 return(m+p+int(m*(24-n)/96))*s
def do(b,m):
 p=b[m[0]];b[m[0]]=0;c=[]
 for a,z in zip(m,m[1:]):
  if abs(R[z]-R[a])==2:
   r=(R[a]+R[z])//2;f=(L[a]+L[z])//2;j=r*4+f//2
   c.append((j,b[j]));b[j]=0
 b[m[-1]]=p
 if p==1 and m[-1]>27:b[m[-1]]=2
 elif p==-1 and m[-1]<4:b[m[-1]]=-2
 return c,p
def un(b,m,c,p):
 b[m[-1]]=0
 for j,v in c:b[j]=v
 b[m[0]]=p
def sr(b,s,d,a,be,nc,q):
 ND[0]+=1
 if ND[0]>BUD:raise O
 if nc>=40:return 0
 q=q if q<64 else 63
 k=(tuple(b),s,nc)
 e=TT.get(k)
 t=e[3] if e else None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 ms=gn(b,s)
 if not ms:return-99999
 if d<=0:
  v=ev(b,s)
  if v>=be:return v
  a=max(a,v)
  ms=[m for m in ms if abs(R[m[1]]-R[m[0]])==2]
  if not ms:return a
  ms.sort(key=lambda m:-len(m))
 else:
  kl=KL[q]
  ms.sort(key=lambda m:(m!=t,0 if abs(R[m[1]]-R[m[0]])==2 else 1,(m[0],m[-1])not in kl,-H.get((m[0],m[-1]),0),-len(m)))
 ao=a;bv=-10**9;bm=ms[0]
 for m in ms:
  c,p=do(b,m)
  cp2=abs(R[m[1]]-R[m[0]])==2
  n2=0 if cp2 else nc+1
  v=-sr(b,-s,d-1,-be,-a,n2,q+1)
  un(b,m,c,p)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:
   if not cp2 and d>0:
    w=(m[0],m[-1]);H[w]=H.get(w,0)+d*d
    if KL[q][0]!=w:KL[q].insert(0,w);del KL[q][2]
   break
 TT[k]=(d,bv,0 if ao<bv<be else 1 if bv>=be else 2,bm)
 return bv
def rt(b,s,nc,ms):
 if len(ms)==1:return ms[0]
 ND[0]=0;bm=ms[0]
 for d in range(1,14):
  try:
   a=-10**9;bv=-10**9;bb=ms[0]
   ms.sort(key=lambda m:0 if m==bm else 1)
   for m in ms:
    c,p=do(b,m)
    n2=0 if abs(R[m[1]]-R[m[0]])==2 else nc+1
    v=-sr(b,-s,d-1,-10**9,-a,n2,1)
    un(b,m,c,p)
    if v>bv:bv=v;bb=m
    if v>a:a=v
   bm=bb
  except O:break
 return bm
def nm(i):return F[L[i]]+str(R[i]+1)
def sq(n):return(ord(n[1])-49)*4+(ord(n[0])-97)//2
def post(p,y):
 q=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except Exception as e:sys.exit(f"{p}: {e}")
MP={".":0,"b":1,"B":2,"w":-1,"W":-2}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();b=[MP[c] for c in t[0]];s=1 if t[1]=="b" else-1;nc=int(t[2])
  ms=[tuple(sq(m[k:k+2])for k in range(0,len(m),2))for m in g["legal_moves"]]
  m=rt(b,s,nc,ms)
  g=post("/move",{"game":g["game"],"move":"".join(nm(x)for x in m)})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
