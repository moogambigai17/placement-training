a,b = map(int,input().split())
print(a+b)
print(a-b)
print(a*b)
if a<0 or b<0:
  c=abs(a)//abs(b)
  d=abs(a)%abs(b)
  print(c*-1)
  print(d*-1)
else:
  print(a//b)
  print(a%b)
