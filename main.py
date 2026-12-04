import json,os,urllib.request as U
E=os.getenv("MAKEFUN_ENV_URL")or exit("no env")
F="abcdefgh"
S=[-1]*128
J=[-1]*128
for q in range(32):
 r=q//4;f=q%4*2+r%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+y//2
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+y//2
M=[0]*32
K=[0]*32
A=[0,1,4,8,13,19,26,0]
for q in range(32):
 r=q//4;f=q%4*2+r%2
 M[q]=A[r]+(4 if 2<=r<=5 and 2<=f<=5 else 0)-(2 if f in(0,7) else 0)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
 K[q]=4*(min(f,7-f)+min(r,7-r))-10
T={}
H=[0]*2048
L=[0]*256
N=[0]
D=[0]
def V(b,w,k,s):
 m=0;p=0;n=0
 x=b
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;n+=1
  m+=300 if k>>q&1 else 100;p+=K[q] if k>>q&1 else M[q]
 x=w
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l;n+=1
  m-=300 if k>>q&1 else 100;p-=K[31-q] if k>>q&1 else M[31-q]
 v=m+p+m*(24-n)//120
 return v if s==0 else -v
def P(q,g,o,t,pa,cp,ou,s):
 a=0
 for d in range(4):
  if not g and (d<2)!=(s==0):continue
  l=J[q*4+d]
  if l<0 or o>>l&1:continue
  y=S[q*4+d]
  if not t>>y&1:continue
  a=1
  c=cp|1<<y
  if not g and (l>27 if s==0 else l<4):ou.append((pa+(l,),c,1))
  else:P(l,g,o&~(1<<y),t&~(1<<y),pa+(l,),c,ou,s)
 if not a and cp:ou.append((pa,cp,0))
def G(b,w,k,s):
 u=b if s==0 else w
 t=w if s==0 else b
 o=b|w
 r=[]
 x=u
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l
  P(q,k>>q&1,o,t,(q,),0,r,s)
 if r:return r
 x=u
 while x:
  l=x&-x;q=l.bit_length()-1;x^=l
  g=k>>q&1
  for d in range(4):
   if not g and (d<2)!=(s==0):continue
   y=S[q*4+d]
   if y>=0 and not o>>y&1:r.append(((q,y),0,1 if not g and (y>27 if s==0 else y<4) else 0))
 return r
def MK(b,w,k,s,pa,cp,cr):
 f=pa[0];t=pa[-1]
 if s==0:b^=1<<f|1<<t;w&=~cp
 else:w^=1<<f|1<<t;b&=~cp
 if k>>f&1:k^=1<<f|1<<t
 elif cr:k|=1<<t
 return b,w,k&~cp
def Z(b,w,k,s,q,p,C,d,a,be,pl):
 N[0]+=1
 if N[0]>12000:
  D[0]=1
  return 0
 if q>=40:return 0
 v=G(b,w,k,s)
 if not v:return pl-100000
 if p>=C:return 0
 if d<=0 and not v[0][1]:return V(b,w,k,s)
 y=(b,w,k,s,q)
 e=T.get(y)
 if e:
  if e[0]>=d:
   c=e[2]
   if e[1]==1 or e[1]==2 and c>=be or e[1]==3 and c<=a:return c
  t=e[3]
 else:t=None
 def O(m):
  pa,cp,cr=m
  if t==(pa[0],pa[-1],cp):return 999999
  if cp:return 500000+cp.bit_count()*100+(cp&k).bit_count()*40+(40 if cr else 0)
  if cr:return 400000
  x=pa[0]|pa[-1]<<5
  if L[pl*2]==x or L[pl*2+1]==x:return 300000
  return H[s*1024+pa[0]*32+pa[-1]]
 v.sort(key=O,reverse=True)
 a0=a
 bs=-100001
 bm=v[0]
 for m in v:
  pa,cp,cr=m
  nb,nw,nk=MK(b,w,k,s,pa,cp,cr)
  sc=-Z(nb,nw,nk,s^1,0 if cp else q+1,p+1,C,d-1,-be,-a,pl+1)
  if D[0]:return 0
  if sc>bs:bs=sc;bm=m
  if sc>a:a=sc
  if a>=be:
   if not cp and not cr:
    x=pa[0]|pa[-1]<<5
    if L[pl*2]!=x:L[pl*2+1]=L[pl*2];L[pl*2]=x
    H[s*1024+pa[0]*32+pa[-1]]+=d*d+1
   break
 if len(T)>150000:T.clear()
 T[y]=(d,2 if bs>=be else 3 if bs<=a0 else 1,bs,(bm[0][0],bm[0][-1],bm[1]))
 return bs
def Rt(b,w,k,s,q,p,C):
 v=G(b,w,k,s)
 if len(v)==1:return v[0]
 N[0]=0;D[0]=0
 bs=v[0]
 for d in range(1,13):
  a=-100001;sc=[]
  for m in v:
   pa,cp,cr=m
   nb,nw,nk=MK(b,w,k,s,pa,cp,cr)
   x=-Z(nb,nw,nk,s^1,0 if cp else q+1,p+1,C,d-1,-100001,-a,1)
   if D[0]:break
   sc.append((x,m))
   if x>a:a=x
  if D[0]:break
  sc.sort(key=lambda z:-z[0])
  v=[m for _,m in sc]
  bs=v[0]
  if sc[0][0]>99872:break
 return bs
def post(p,body):
 q=U.Request(E+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with U.urlopen(q) as r:return json.load(r)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  pp=g["position"].split()
  b=w=k=0
  for i,ch in enumerate(pp[0]):
   if ch==".":continue
   x=1<<i
   if ch in "bB":b|=x
   else:w|=x
   if ch.isupper():k|=x
  s=0 if pp[1]=="b" else 1
  mv=Rt(b,w,k,s,int(pp[2]),g["plies"],g["max_plies"])
  ms="".join(F[x%4*2+x//4%2]+str(x//4+1) for x in mv[0])
  if ms not in g["legal_moves"]:ms=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":ms})
 print(g["game"],g.get("outcome"),g.get("reason"))
print("done",g.get("wins"),g.get("draws"),g.get("losses"))
