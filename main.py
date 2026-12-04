# tiny-checkers (MIT): bitboard alpha-beta, fixed node budget, deterministic
import json,os,urllib.request as U
EU=os.environ['MAKEFUN_ENV_URL']
def post(p,b):
 with U.urlopen(U.Request(EU+p,json.dumps(b).encode(),{'content-type':'application/json'}))as f:return json.load(f)
SQ=[(9*(i//4)+(i%4)*2+(i//4)%2)//2 for i in range(32)]
NM={SQ[i]:'abcdefgh'[(i%4)*2+i//4%2]+str(i//4+1) for i in range(32)}
V=sum(1<<b for b in SQ)
RK=[sum(1<<SQ[i] for i in range(4*r,4*r+4)) for r in range(8)]
CR=RK[7],RK[0]
FW=(4,5),(-4,-5)
AD=4,5,-4,-5
CEN=sum(1<<SQ[i] for i in(13,14,17,18))
MID=sum(1<<SQ[i] for i in(9,10,13,14,17,18,21,22))
ADV=0,1,2,4,7,10,14
def gen(P,O,K,s,lf=0):
 E=V&~(P|O);F=P&K if s else P;B=P if s else P&K
 S=((F<<4&O)<<4&E)>>8|((F<<5&O)<<5&E)>>10|((B>>4&O)>>4&E)<<8|((B>>5&O)>>5&E)<<10
 if S:
  o=[]
  while S:l=S&-S;S^=l;q=l.bit_length()-1;jump(q,P^l,O,K&~l,E|l,K>>q&1,s,(q,),o)
  return o,1
 if lf:return F<<4&E|F<<5&E|B>>4&E|B>>5&E,0
 o=[]
 for d,T in(4,F<<4&E),(5,F<<5&E),(-4,B>>4&E),(-5,B>>5&E):
  while T:l=T&-T;T^=l;t=l.bit_length()-1;o.append((t-d)*36+t)
 return o,0
def child(P,K,m,s):
 f,t=divmod(m,36);a=1<<f;b=1<<t
 return P^a^b,K^a^b if K&a else K|b if b&CR[s]else K,(f,t)
def jump(q,P,O,K,E,kg,s,pa,o):
 n=0
 for d in AD if kg else FW[s]:
  m=q+d;l=m+d
  if 0<=l<36 and O>>m&1 and E>>l&1:
   n=1;x=1<<m;y=1<<l
   if not kg and y&CR[s]:o.append((P|y,O^x,K&~x|y,pa+(l,)))
   else:jump(l,P,O^x,K&~x,E^x^y,kg,s,pa+(l,),o)
 if not n and len(pa)>1:b=1<<q;o.append((P|b,O,K|b if kg else K,pa))
def ev(P,O,K,s):
 pm=P&~K;om=O&~K;pk=P&K;ok=O&K
 a=pm.bit_count();b=om.bit_count();c=pk.bit_count();e=ok.bit_count()
 m=100*(a-b)+130*(c-e)
 if s:pm,om=om,pm
 v=10*((pm&RK[0]).bit_count()-(om&RK[7]).bit_count())+4*((pm&MID).bit_count()-(om&MID).bit_count())
 for r in range(1,7):v+=ADV[r]*((pm&RK[r]).bit_count()-(om&RK[7-r]).bit_count())
 if s:v=-v
 return m+v+6*((pk&CEN).bit_count()-(ok&CEN).bit_count())+m*(24-a-b-c-e)//40
TT={};H=[0]*2592;N=[0];KL={};W=30000
class Stop(Exception):pass
def search(P,O,K,s,n,d,al,be,ply):
 N[0]+=1
 if N[0]>LIM:raise Stop
 if n>=40:return 0
 mv,cap=gen(P,O,K,s,d<=0)
 if not mv:return ply-W
 if d<=0 and not cap:return ev(P,O,K,s)
 L=len(mv)
 if L==1 and ply:d+=1
 k=P,O,K,s;e=TT.get(k);bi=-1
 if e:
  if e[0]>=d and(e[1]==0 or e[1]==1 and e[2]>=be or e[1]==2 and e[2]<=al):return e[2]
  bi=e[3]
 hb=s*1296
 if cap:o=list(range(L))
 else:kl=KL.get(ply);o=sorted(range(L),key=lambda i:H[hb+mv[i]]+(mv[i]==kl)*2**30,reverse=1)
 if 0<=bi<L:o.remove(bi);o.insert(0,bi)
 best=-2*W;bm=o[0];a0=al;n2=0 if cap else n+1
 for j,i in enumerate(o):
  if cap:P2,O2,K2,pa=mv[i]
  else:P2,K2,pa=child(P,K,mv[i],s);O2=O
  if j==0:v=-search(O2,P2,K2,1-s,n2,d-1,-be,-al,ply+1)
  else:
   r=not cap and d>2 and j>2
   v=-search(O2,P2,K2,1-s,n2,d-1-r,-al-1,-al,ply+1)
   if r and v>al:v=-search(O2,P2,K2,1-s,n2,d-1,-al-1,-al,ply+1)
   if al<v<be:v=-search(O2,P2,K2,1-s,n2,d-1,-be,-al,ply+1)
  if v>best:
   best=v;bm=i
   if v>al:
    al=v
    if v>=be:
     if not cap:H[hb+mv[i]]+=d*d;KL[ply]=mv[i]
     break
 TT[k]=d,(best>=be)+2*(best<=a0),best,bm
 return best
def think(P,O,K,s,n,bu):
 global LIM
 mv,cap=gen(P,O,K,s);N[0]=0
 pth=lambda i:mv[i][3]if cap else child(P,K,mv[i],s)[2]
 if len(mv)<2:return pth(0)
 LIM=bu;bm=pth(0)
 try:
  for d in range(1,60):
   v=search(P,O,K,s,n,d,-2*W,2*W,0);e=TT.get((P,O,K,s))
   if not e:break
   bm=pth(e[3])
   if N[0]*3>bu or abs(v)>W-500:break
 except Stop:pass
 return bm
TN=7000000;u=0
while 1:
 g=post('/game',{})
 if g['status']=='done':break
 TT.clear();H=[0]*2592;KL.clear()
 while g['status']=='your_move':
  p,c,n=g['position'].split();b=w=k=0
  for i,x in enumerate(p):
   y=1<<SQ[i]
   if x in'bB':b|=y
   if x in'wW':w|=y
   if x in'BW':k|=y
  s=c=='w';P,O=(w,b)if s else(b,w)
  pa=think(P,O,k,s,int(n),min(20000,max(500,(TN-u)//(g['games']-g['game']+1)//35)));u+=N[0]
  g=post('/move',{'game':g['game'],'move':''.join(NM[q]for q in pa)})
