num = abs(int(input()))
maxi = -1
secmax = -1
if num==0:
  print("-1")
else:
  while num > 0:
    dig = num % 10
    if dig > maxi:
      secmax = maxi
      maxi=dig
    elif dig < maxi and dig > secmax:
      secmax = dig
      
    num = num // 10
  
  print(secmax)
