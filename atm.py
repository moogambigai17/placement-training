amt = int(input())
withdrawal = int(input())
if amt>0:
  if withdrawal>0:
    if withdrawal%100 == 0:
      if withdrawal <= amt:
        if amt-withdrawal >=1000:
          print(f"Remaining Balance: {amt-withdrawal}")
        else:
          print("Minimum balance of Rs. 1000 must be maintained")
      else:
        print("Insufficient balance")
    else:
      print("Withdrawal amount must be a multiple of 100")
  else:
    print("Invalid withdrawal amount")
else:
  print("Insufficient balance")
