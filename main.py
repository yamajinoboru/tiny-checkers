import os,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL','')
R=[i//4 for i in range(32)]
C=[2*(i%4)+(i//4&1) for i in range(32)]
def ix(r,c):
 return r*4+c//2 if 0<=r<8 and 0<=c<8 else -1
ADJ=[tuple((d,ix(R[i]+d,C[i]+e),ix(R[i]+2*d,C[i]+2*e)) for d,e in ((-1,-1),(-1,1),(1,-1),(1,1))) for i in range(32)]
PM=[8,14,14,10,2,6,6,2,4,10,10,6,8,14,14,8,12,20,20,14,22,28,28,20,30,36,36,32,0,0,0,0]
PK=[-6,-2,0,2,-2,6,8,2,-4,10,12,4,4,14,12,-4,-4,12,14,4,4,10,12,-4,2,8,6,-2,2,0,-2,-6]
INF=100000
LIM=20000
TT={}
NOD=[0]
class Cut(Exception): pass
def ev(b,s):
 mt=0;ps=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:mt+=100;ps+=PM[i]
   elif p==2:mt+=145;ps+=PK[i]
   elif p==-1:mt-=100;ps-=PM[31-i]
   else:mt-=145;ps-=PK[31-i]
 return (mt+ps+mt*(24-n)//48)*s+4
def jmp(b,st,p,s,path,tk,out):
 ext=False
 for d,o,l in ADJ[st]:
  if l>=0 and b[l]==0 and b[o]*s<0 and (abs(p)==2 or d*s>0):
   ext=True;q=b[o];b[st]=0;b[o]=0;b[l]=p
   if (p==1 and R[l]==7) or (p==-1 and R[l]==0):out.append((path+(l,),tk+(o,)))
   else:jmp(b,l,p,s,path+(l,),tk+(o,),out)
   b[st]=p;b[o]=q;b[l]=0
 if not ext and len(path)>1:out.append((path,tk))
def caps(b,s):
 out=[]
 for i,p in enumerate(b):
  if p*s>0:jmp(b,i,p,s,(i,),(),out)
 return out
def gen(b,s):
 cp=caps(b,s)
 if cp:return cp
 ms=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d,o,l in ADJ[i]:
    if o>=0 and b[o]==0 and (abs(p)==2 or d*s>0):ms.append(((i,o),()))
 return ms
def anym(b,s):
 for i,p in enumerate(b):
  if p*s>0:
   for d,o,l in ADJ[i]:
    if o>=0 and b[o]==0 and (abs(p)==2 or d*s>0):return True
 return False
def app(b,m):
 p=b[m[0][0]];b[m[0][0]]=0
 for t in m[1]:b[t]=0
 z=m[0][-1]
 if p==1 and R[z]==7:p=2
 if p==-1 and R[z]==0:p=-2
 b[z]=p
def neg(b,s,d,a,be,pl):
 NOD[0]+=1
 if NOD[0]>LIM:raise Cut
 a0=a;be0=be
 k=(tuple(b),s)
 e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 if d<=0:
  mv=caps(b,s)
  if not mv:
   if not anym(b,s):return -INF+pl
   return ev(b,s)
 else:
  mv=gen(b,s)
  if not mv:return -INF+pl
 tm=e[3] if e else None
 def key(m):
  v=1000000 if m==tm else 0
  for t in m[1]:v+=145 if abs(b[t])==2 else 100
  if b[m[0][0]]==1 and m[0][-1]>=28:v+=60
  if b[m[0][0]]==-1 and m[0][-1]<=3:v+=60
  return v
 mv.sort(key=key,reverse=True)
 bm=None;bv=-INF
 ext=1 if len(mv)==1 and mv[0][1] and pl<24 else 0
 for m in mv:
  nb=list(b);app(nb,m)
  v=-neg(nb,-s,d-1+ext,-be,-a,pl+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:break
 fl=0
 if bv<=a0:fl=2
 elif bv>=be0:fl=1
 if len(TT)>300000:TT.clear()
 TT[k]=(d,bv,fl,bm)
 return bv
def best(b,s):
 mv=gen(b,s)
 if len(mv)==1:return mv[0]
 pick=mv[0];NOD[0]=0
 for d in range(2,40):
  if d>2 and NOD[0]>LIM*11//20:break
  try:
   v=neg(b,s,d,-INF,INF,0)
   e=TT.get((tuple(b),s))
   if e and e[3]:pick=e[3]
   if abs(v)>INF-200:break
  except Cut:break
 return pick
def post(p,o):
 q=urllib.request.Request(U+p,json.dumps(o).encode(),{'Content-Type':'application/json'})
 with urllib.request.urlopen(q) as r:return json.load(r)
def sqn(i):return chr(97+C[i])+str(R[i]+1)
def parse(pos):
 tb={'.':0,'b':1,'B':2,'w':-1,'W':-2}
 return [tb[ch] for ch in pos[:32]],(1 if pos[33]=='b' else -1)
def main():
 g=post('/game',{})
 while g.get('status')!='done':
  while g.get('status')=='your_move':
   b,s=parse(g['position'])
   m=best(b,s)
   t=''.join(sqn(i) for i in m[0])
   if t not in g.get('legal_moves',[]):t=g['legal_moves'][0]
   g=post('/move',{'game':g['game'],'move':t})
  g=post('/game',{})
main()
