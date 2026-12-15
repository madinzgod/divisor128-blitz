import os
from math import gcd,isqrt
S=(2,3,5,7,11,13,17,19,23,29,31,37)
def prime(n):
 for p in S:
  if n%p==0:return n==p
 d,s=n-1,0
 while d%2==0:d//=2;s+=1
 for a in S:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def rho(n):
 if n%2==0:return 2
 c=1
 while True:
  y,r,q,g=c+1,1,1,1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(128,r-k)):y=(y*y+c)%n;q=q*abs(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g==1:ys=(ys*ys+c)%n;g=gcd(abs(x-ys),n)
  if g!=n:return g
  c+=1
def factor(n,o):
 if n>1:
  if prime(n):o[n]=o.get(n,0)+1
  elif isqrt(n)**2==n:factor(isqrt(n),o);factor(isqrt(n),o)
  else:d=rho(n);factor(d,o);factor(n//d,o)
def sigma(n):
 o={}
 for p in S:
  while n%p==0:o[p]=o.get(p,0)+1;n//=p
 factor(n,o)
 t=1
 for p,e in o.items():t*=(pow(p,e+1)-1)//(p-1)
 return t
I=os.environ.get("MAKEFUN_INPUT_DIR","/input");O=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f.endswith(".in"):
  c={}
  lines=[]
  for tok in open(os.path.join(I,f),"rb").read().split()[1:]:
   x=int(tok)
   if x not in c:c[x]=sigma(x)
   lines.append(str(c[x]))
  open(os.path.join(O,f[:-3]+".out"),"w").write("\n".join(lines)+"\n")
