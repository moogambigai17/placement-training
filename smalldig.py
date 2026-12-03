num = abs(int(input()))
if num==0:
  print("0")
else:
  mini = 9
  while num > 0:
    nu = num % 10
    if nu < mini:
      mini=nu
      
    num = num // 10
  
  print(mini)
