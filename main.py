import os,math
def R(n):
 for c in range(1,99):
  x=y=2;d=1
  while d<2:
   x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=math.gcd(x-y,n)
  if d<n:return d
def F(n,r):
 if n>1:
  d=n-1;s=(d&-d).bit_length()-1;d>>=s
  if all(pow(a,d,n)%(n-1)<2 or any(pow(a,d<<j,n)==n-1 for j in range(s))for a in range(38)):r[n]=r.get(n,0)+1
  else:d=R(n);F(d,r);F(n//d,r)
os.chdir('/input');f=os.listdir()[0];c={}
a=open(f).read().split()[1:]
for x in a:
 if x not in c:
  n=int(x);r={}
  while n%2<1:n//=2;r[2]=r.get(2,0)+1
  F(n,r);c[x]=math.prod((p**-~r[p]-1)//~-p for p in r)
open('/output/'+f[:-2]+'out','w').write('\n'.join(str(c[x])for x in a))
