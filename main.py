# v6 engine: draw threshold 15 (official scorer 1146 Elo on trial-0 vs v5 1110; 36-pt gap is within noise). Golfed alpha-beta + capture quiescence, CAP 30000 nodes per depth, king 160, centre/back-rank bonuses.
import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
W=[chr(97+(i%4)*2+(i//4)%2)+str(i//4+1) for i in range(32)]
N=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 N.append([(r+dr)*4+(f+df)//2 if 0<=f+df<8 and 0<=r+dr<8 else -1 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1))])
# NB2[i][d] = landing square after jumping over neighbour (or -1).
L=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 L.append([(r+2*dr)*4+(f+2*df)//2 if 0<=f+2*df<8 and 0<=r+2*dr<8 else -1 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1))])
def D(p,s):
 return range(4) if abs(p)==2 else (0,1) if s==1 else (2,3)
def J(b,i,s,p,o):
 a=0
 for d in D(b[i],s):
  t=N[i][d];l=L[i][d]
  if t<0 or l<0 or b[t]*s>=0 or b[l]: continue
  a=1;c=b[:];c[l]=c[i];c[i]=0;c[t]=0
  if abs(b[i])==1 and l//4==(7 if s==1 else 0):
   c[l]=2*s;o.append((p+[l],c,len(p)))
  else: J(c,l,s,p+[l],o)
 if not a and len(p)>1: o.append((p,b,len(p)-1))
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0: J(b,i,s,[i],c)
 if c: return c
 o=[]
 for i,p in enumerate(b):
  if p*s<=0: continue
  for d in D(p,s):
   t=N[i][d]
   if t>=0 and not b[t]:
    n=b[:];n[t]=n[i];n[i]=0
    if abs(p)==1 and t//4==(7 if s==1 else 0): n[t]=2*s
    o.append(([i,t],n,0))
 return o
def P(z):
 a=z.split();m={".":0,"b":1,"B":2,"w":-1,"W":-2}
 return [m[c] for c in a[0]],1 if a[1]=="b" else -1,int(a[2])
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   v=100 if abs(p)==1 else 160
   if abs(p)==1:
    r=i//4;v+=(r if p>0 else 7-r)*3
    f=(i%4)*2+(i//4)%2
    if 2<=f<=5: v+=4
    if (p>0 and r==0) or (p<0 and r==7): v+=6
   t+=v if p*s>0 else -v
 return t
T={};n=[0];C=30000;K=100000
def S(b,s,d,a,e,c):
 n[0]+=1
 if n[0]>C: raise StopIteration
 if c>=15: return 0
 k=(tuple(b),s);t=T.get(k)
 if t and t[0]>=d:
  if t[2]==0: return t[1]
  if t[2]==1 and t[1]>=e: return t[1]
  if t[2]==2 and t[1]<=a: return t[1]
 m=G(b,s)
 if not m: return -K+(100-d)
 if d<=0:
  v=E(b,s)
  if v>=e: return e
  if v>a: a=v
  m=[x for x in m if x[2]>0];m.sort(key=lambda x:-x[2])
  for _,y,_ in m:
   v=-S(y,-s,0,-e,-a,0)
   if v>a: a=v
   if a>=e: break
  return a
 o=a;m.sort(key=lambda x:-x[2])
 if t and t[3]: m.sort(key=lambda x:0 if x[0]==t[3] else 1)
 w=-K;z=None
 for p,y,cp in m:
  v=-S(y,-s,d-1,-e,-a,0 if cp else c+1)
  if v>w: w=v;z=p
  if w>a: a=w
  if a>=e: break
 T[k]=(d,w,1 if w>=e else 2 if w<=o else 0,z)
 return w
def q(p,y):
 r=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x: return json.load(x)
 except Exception as ex: sys.exit(f"{p}: {ex}")
def B(b,s,lg):
 ls=set(lg);m=G(b,s)
 if not m: return None
 me=[("".join(W[i] for i in p),y,cp) for p,y,cp in m if "".join(W[i] for i in p) in ls]
 if not me: return lg[0]
 bs=me[0][0]
 for d in range(1,9):
  n[0]=0
  try:
   sc=[]
   for ms,y,cp in me:
    sc.append((-S(y,-s,d-1,-K,K,0 if cp else 1),ms))
   sc.sort(reverse=True);bs=sc[0][1]
  except StopIteration: break
 return bs
while 1:
 g=q("/game",{})
 if g.get("status")=="done": break
 b,s,c=P(g["position"]);lg=g.get("legal_moves") or []
 if not lg: break
 m=B(b,s,lg)
 if m is None: q("/resign",{"game":g["game"]});continue
 q("/move",{"game":g["game"],"move":m})
