import sys
from gmpy2 import mpz
D=int(sys.argv[1]); N=D*4  # terms until 2^-N tiny
D10=mpz(10)**(D+10)
lo=mpz(0)
for n in range(1,N+1):
    lo+= D10//((mpz(1)<<n)-3)
hi=lo+N+2
a=str(lo)[:-0 or None]
sa=str(lo); sb=str(hi)
# common prefix digits (S<1: 0.xxxxx -> lo has D+10 digits with leading zero stripped)
sa=sa.zfill(D+10); sb=sb.zfill(D+10)
k=0
while k<len(sa) and sa[k]==sb[k]: k+=1
digs=sa[:k]
print(len(digs)-1) 
open('digits.txt','w').write(digs[1:] if digs[0]=='0' else digs)
# CF
def cf(p,q):
    out=[]
    while q:
        a=p//q; out.append(int(a)); p,q=q,p-a*q
    return out
c1=cf(lo,mpz(10)**(D+10)); c2=cf(hi,mpz(10)**(D+10))
k=0
while k<min(len(c1),len(c2))-1 and c1[k]==c2[k]: k+=1
cfp=c1[:k]
print(len(cfp)); open('continued_fraction.txt','w').write(','.join(map(str,cfp)))
mx=max(cfp[1:]); print('max',mx,cfp.index(mx),'>=10',sum(1 for x in cfp[1:] if x>=10),'>=100',sum(1 for x in cfp[1:] if x>=100))
