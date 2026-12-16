import os,math
S=b'\2\3\5\7\v\r\21\23\27\35\37%'
def P(n):
 d=n-1;s=(d&-d).bit_length()-1
 return all((x:=pow(a,d>>s,n))in[1,d]or any((x:=x*x%n)==d for _ in[0]*~-s)for a in S if a%n)
def R(n,c=1):
 x=y=d=1
 while d<2:x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=math.gcd(x-y,n)
 return d if d<n else R(n,c+1)
F=lambda n:2 if n%2<1 else n if P(n)else F(R(n))
def s(n):
 if n<2:return 1
 p=F(n);q=p
 while n%p<1:n//=p;q*=p
 return(q-1)//(p-1)*s(n)
f,=os.listdir('/input')
print(*map(s,map(int,open('/input/'+f).read().split()[1:])),sep='\n',file=open('/output/'+f[:-2]+'out','w'))
