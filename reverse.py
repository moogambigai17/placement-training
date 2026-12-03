n =int(input())
sign = 1
if n < 0:
  sign = -1
n = abs(n)  
rev = 0
while n > 0:
  dig = n % 10
  rev = rev*10+dig
  n = n //10
print(rev*sign)
