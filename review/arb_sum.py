import sys,time
from flint import arb, ctx
D=int(sys.argv[1]); prec=int(D*3.3219281)+300; ctx.prec=prec
N=int(D*3.3219281)+280
t=time.time()
S=arb(0); one=arb(1)
for n in range(1,N+1):
    S+= one/arb((1<<n)-3)
    if n%50000==0: print(n,time.time()-t,flush=True)
S+= arb(0).union(arb(2)**(-(N-1)))
print('radius',S.rad().str(3),flush=True)
s=S.mid().str(D+40,radius=False,more=False)
open('rev_arb.txt','w').write(s)
print('done')

from flint import fmpq, fmpz
mant,exp=S.mid().man_exp()
mid=fmpq(int(mant))*fmpq(2)**int(exp) if int(exp)>=0 else fmpq(int(mant),1<<(-int(exp)))
rm,re_=S.rad().man_exp()
rad=fmpq(int(rm),1<<(-int(re_))) if int(re_)<0 else fmpq(int(rm))*fmpq(2)**int(re_)
def cf(x):
    out=[]
    p,q=int(x.p),int(x.q)
    while q:
        a=p//q; out.append(a); p,q=q,p-a*q
    return out
c1=cf(mid-rad); c2=cf(mid+rad)
k=0
while k<min(len(c1),len(c2))-1 and c1[k]==c2[k]: k+=1
open('rev_cf.txt','w').write(','.join(map(str,c1[:k])))
print('cf terms',k)
