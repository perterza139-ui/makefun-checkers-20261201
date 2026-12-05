# v7b engine: node cap C=16000 (official scorer 1201 Elo on trial-0 vs v6 1146; +55, clears the >1196 bar). 2W/17D/5L, 228.4s/360s clock, max 335ms/move, 2026-12-05. Golfed alpha-beta + capture quiescence, piece-square tables, endgame scaling, TT/killer/history ordering, iterative deepening to depth 19, draw threshold 40.
import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
W=[chr(97+(i%4)*2+(i//4)%2)+str(i//4+1) for i in range(32)]
N=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 N.append([(r+dr)*4+(f+df)//2 if 0<=f+df<8 and 0<=r+dr<8 else -1 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1))])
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
def G(b,s,q=0):
 c=[]
 for i,p in enumerate(b):
  if p*s>0: J(b,i,s,[i],c)
 if c: return c
 o=[];h=0
 for i,p in enumerate(b):
  if p*s<=0: continue
  for d in D(p,s):
   t=N[i][d]
   if t>=0 and not b[t]:
    if q: h+=1;continue
    n=b[:];n[t]=n[i];n[i]=0
    if abs(p)==1 and t//4==(7 if s==1 else 0): n[t]=2*s
    o.append(([i,t],n,0))
 return h if q else o
def P(z):
 a=z.split();m={".":0,"b":1,"B":2,"w":-1,"W":-2}
 return [m[c] for c in a[0]],1 if a[1]=="b" else -1,int(a[2])
A=[];F=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2
 x=14-abs(2*r-7)-abs(2*f-7)
 A.append(100+3*r+x+(8 if r==0 else 0))
 F.append(170+2*x)
V=((),A,F,[],F[::-1],A[::-1])
def E(b,s):
 t=h=0
 for i,p in enumerate(b):
  if p:
   v=V[p][i];t+=v if p>0 else -v;h+=1
 return s*(t+t*(24-h)//48)
T={};H={};I={};n=0;C=16000;K=100000
def S(b,s,d,a,e,c,l,m=None):
 global n
 n+=1
 if n>C: raise StopIteration
 if c>=40: return 0
 k=(tuple(b),s,c);t=T.get(k)
 if l and t and t[0]>=d:
  v=t[1];f=t[2]
  if not f or f==1 and v>=e or f==2 and v<=a: return v
 if m is None: m=G(b,s,d<=0)
 if not m: return l-K
 if type(m)==int: return E(b,s)+min(m,12)-6
 cp=m[0][2]
 o=a;z=t and t[3];j=I.get(l)
 if cp: m.sort(key=lambda x:(x[0]==z,sum(-p*s for p in x[1] if p*s<0)*-4+(x[1][x[0][-1]]-b[x[0][0]])*s),reverse=True)
 else: m.sort(key=lambda x:(x[0]==z,x[0]==j,H.get((s,*x[0]),0)),reverse=True)
 w=-K
 for p,y,h in m:
  v=-S(y,-s,max(0,d-1),-e,-a,0 if h else c+1,l+1)
  if v>w: w=v;z=p
  if w>a: a=w
  if a>=e:
   if not h:
    I[l]=p;k1=(s,*p);H[k1]=H.get(k1,0)+d*d
   break
 if not l or abs(w)<K-100: T[k]=(d,w,1 if w>=e else 2 if w<=o else 0,z)
 return w
def q(p,y):
 r=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x: return json.load(x)
 except Exception as ex: sys.exit(f"{p}: {ex}")
def B(b,s,lg,c):
 global n
 if len(lg)==1: return lg[0]
 ls=set(lg);m=[x for x in G(b,s) if "".join(W[i] for i in x[0]) in ls]
 if not m: return lg[0] if G(b,s) else None
 if len(T)>40000: T.clear()
 H.clear();I.clear();n=0;k=(tuple(b),s,c);p=m[0][0]
 for d in range(1,19):
  try: v=S(b,s,d,-K,K,c,0,m)
  except StopIteration: break
  p=T[k][3]
  if abs(v)>K-100: break
 return "".join(W[i] for i in p)
while 1:
 g=q("/game",{})
 if g.get("status")=="done": break
 b,s,c=P(g["position"]);lg=g.get("legal_moves") or []
 if not lg: break
 m=B(b,s,lg,c)
 if m is None: q("/resign",{"game":g["game"]});continue
 q("/move",{"game":g["game"],"move":m})
