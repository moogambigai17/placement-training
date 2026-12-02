amt= float(input())
if amt>10000:
  dis = amt*(20/100)
elif amt>=5000 :
  dis = amt*(10/100)
elif amt>=2000 :
  dis = amt*(5/100)
else:
  dis = 0
  
amt -= dis
print(f"Discount Amount: {dis:.2f}")
print(f"Final Bill: {amt:.2f}")  
