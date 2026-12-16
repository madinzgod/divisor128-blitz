import os,math
S=2,3,5,7,11,13,17,19,23,29,31,37
def P(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 return all((x:=pow(a,d,n))in(1,n-1)or any((x:=x*x%n)==n-1 for _ in[0]*~-s)for a in S)
def R(n):
 for c in range(99):
  x=y=d=1
  while d<2:x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=math.gcd(x-y,n)
  if d<n:return d
def s(n):
 L=[];A=L.append;t=1
 F=lambda n:n>1 and(A(n)if P(n)else(F(d:=R(n)),F(n//d)))
 for p in S:
  while n%p<1:A(p);n//=p
 F(n)
 for p in{*L}:t*=(p**(L.count(p)+1)-1)//(p-1)
 return t
os.chdir('/input');f=os.listdir()[0];d=open(f).read().split()[1:]
open('/output/'+f[:-2]+'out','w').write('\n'.join(str(s(int(t)))for t in d)+'\n')
