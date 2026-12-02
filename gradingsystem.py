s1 = int(input())
s2 = int(input())
s3 = int(input())
s4 = int(input())
s5 = int(input())
total = s1+s2+s3+s4+s5
average = total/5
print(f"Total Marks: {total}")
print(f"Average Marks: {average:.2f}")
if average > 89:
  print("Grade: A")
elif average >79:
  print("Grade: B")
elif average > 69:
  print("Grade: C")
elif average > 59:
  print("Grade: D")
elif average > 49:
  print("Grade: E")
else:
  print("Grade: Fail")
