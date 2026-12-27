# Own check for #1050: plain Python integers, no gmpy2/flint. Fixed point with D digits + guard;
# S*10^K bracketed by [sum floor(10^K/(2^n-3)), that + N + tail]; compare digits and CF prefix.
import sys; sys.set_int_max_str_digits(0)
from fractions import Fraction
D=int(sys.argv[2]); K=D+30
N=int(K*3.33)+40  # 2^-N << 10^-K
s=0; t=10**K
for n in range(1,N+1): s+=t//((1<<n)-3)
lo=s; hi=s+N+2
ls=str(lo).zfill(K); hs=str(hi).zfill(K)
i=0
while i<K and ls[i]==hs[i]: i+=1
dig=open(sys.argv[1]+'/data/digits.txt').read().strip()
dig=dig.replace('0.','',1) if dig.startswith('0.') else dig
mine=ls[:i]
print('certified own digits',len(mine),'match' if dig.startswith(mine[:min(len(mine),len(dig))]) else 'DIFF')
def cf(a,b):
    out=[]
    while b:
        q=a//b; out.append(q); a,b=b,a-q*b
    return out
c1=cf(lo,10**K); c2=cf(hi,10**K); j=0
while j<min(len(c1),len(c2)) and c1[j]==c2[j]: j+=1
ref=[int(x) for x in open(sys.argv[1]+'/data/continued_fraction.txt').read().replace(';',',').replace('[','').replace(']','').split(',') if x.strip()]
print('certified own CF terms',j-1,'match' if ref[:j-1]==c1[:j-1] else 'DIFF')
