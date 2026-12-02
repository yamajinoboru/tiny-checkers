import os,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL','')
R=[i//4 for i in range(32)]
F=[2*(i%4)+(i//4&1) for i in range(32)]
def _ix(r,f):
 return r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
NB=[]
for i in range(32):
 t=[]
 for dr,df in ((-1,-1),(-1,1),(1,-1),(1,1)):
  t.append((dr,_ix(R[i]+dr,F[i]+df),_ix(R[i]+2*dr,F[i]+2*df)))
 NB.append(tuple(t))
PM=[8,14,14,10,2,6,6,2,4,10,10,6,8,14,14,8,12,20,20,14,22,28,28,20,30,36,36,32,0,0,0,0]
PK=[-6,-2,0,2,-2,6,8,2,-4,10,12,4,4,14,12,-4,-4,12,14,4,4,10,12,-4,2,8,6,-2,2,0,-2,-6]
MATE=100000
LIM=20000
TT={}
NOD=[0]
class AB(Exception): pass
def ev(b,s):
 mt=0;ps=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:mt+=100;ps+=PM[i]
   elif p==2:mt+=145;ps+=PK[i]
   elif p==-1:mt-=100;ps-=PM[31-i]
   else:mt-=145;ps-=PK[31-i]
 t=mt+ps+mt*(24-n)//48
 return t*s+4
def _cap(b,s,p,sd,path,taken,out):
 hit=False
 for dr,o,l in NB[s]:
  if l>=0 and b[o]*sd<0 and b[l]==0 and (abs(p)==2 or dr*sd>0):
   hit=True;q=b[o];b[s]=0;b[o]=0;b[l]=p
   if (p==1 and R[l]==7) or (p==-1 and R[l]==0):out.append((path+(l,),taken+(o,)))
   else:_cap(b,l,p,sd,path+(l,),taken+(o,),out)
   b[s]=p;b[o]=q;b[l]=0
 if not hit and len(path)>1:out.append((path,taken))
def caps(b,sd):
 cp=[]
 for i,p in enumerate(b):
  if p*sd>0:_cap(b,i,p,sd,(i,),(),cp)
 return cp
def gen(b,sd):
 cp=caps(b,sd)
 if cp:return cp
 ms=[]
 for i,p in enumerate(b):
  if p*sd>0:
   for dr,o,l in NB[i]:
    if o>=0 and b[o]==0 and (abs(p)==2 or dr*sd>0):ms.append(((i,o),()))
 return ms
def anymove(b,sd):
 for i,p in enumerate(b):
  if p*sd>0:
   for dr,o,l in NB[i]:
    if o>=0 and b[o]==0 and (abs(p)==2 or dr*sd>0):return True
 return False
def app(b,m,sd):
 p=b[m[0][0]];b[m[0][0]]=0
 for t in m[1]:b[t]=0
 if p==1 and R[m[0][-1]]==7:p=2
 if p==-1 and R[m[0][-1]]==0:p=-2
 b[m[0][-1]]=p
def neg(b,sd,d,a,be,pl):
 NOD[0]+=1
 if NOD[0]>LIM:raise AB
 a0=a;be0=be
 k=(tuple(b),sd)
 e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 if d<=0:
  mv=caps(b,sd)
  if not mv:
   if not anymove(b,sd):return -MATE+pl
   return ev(b,sd)
 else:
  mv=gen(b,sd)
  if not mv:return -MATE+pl
 tm=e[3] if e else None
 def key(m):
  v=1000000 if m==tm else 0
  for t in m[1]:v+=145 if abs(b[t])==2 else 100
  if m[0][-1] in (28,29,30,31) and b[m[0][0]]==1:v+=60
  if m[0][-1] in (0,1,2,3) and b[m[0][0]]==-1:v+=60
  return v
 mv.sort(key=key,reverse=True)
 bm=None;best=-MATE
 ext=1 if len(mv)==1 and mv[0][1] and pl<24 else 0
 for m in mv:
  nb=list(b);app(nb,m,sd)
  v=-neg(nb,-sd,d-1+ext,-be,-a,pl+1)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:break
 fl=0
 if best<=a0:fl=2
 elif best>=be0:fl=1
 if len(TT)>300000:TT.clear()
 TT[k]=(d,best,fl,bm)
 return best
def best(b,sd):
 mv=gen(b,sd)
 if len(mv)==1:return mv[0]
 bm=mv[0];NOD[0]=0
 for d in range(2,40):
  if NOD[0]>LIM*11//20 and d>2:break
  try:
   v=neg(b,sd,d,-MATE,MATE,0)
   e=TT.get((tuple(b),sd))
   if e and e[3]:bm=e[3]
   if abs(v)>MATE-200:break
  except AB:break
 return bm
def post(p,o):
 q=urllib.request.Request(U+p,json.dumps(o).encode(),{'Content-Type':'application/json'})
 with urllib.request.urlopen(q) as r:return json.load(r)
def sq(i):return chr(97+F[i])+str(R[i]+1)
def parse(pos):
 b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c] for c in pos[:32]]
 return b,1 if pos[33]=='b' else -1
def main():
 g=post('/game',{})
 while g.get('status')!='done':
  while g.get('status')=='your_move':
   b,sd=parse(g['position'])
   m=best(b,sd)
   s=''.join(sq(i) for i in m[0])
   if s not in g.get('legal_moves',[]):s=g['legal_moves'][0]
   g=post('/move',{'game':g['game'],'move':s})
  g=post('/game',{})
main()
