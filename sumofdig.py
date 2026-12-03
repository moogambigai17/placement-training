num = abs(int(input()))
sum = 0
sum2 = 0
while num > 0:
    num1 = num % 10
    if num1 % 2 == 0:
      sum += num1
      
    else:
      sum2 += num1
      
    num = num // 10  
 
print(f"Sum of even digits={sum}") 
print(f"Sum of odd digits={sum2}")
