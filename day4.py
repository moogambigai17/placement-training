1. Given two integers L and R, print every Strong number in the inclusive range from L to R, in increasing order.

What are L and R?

L is the lower (starting) limit of the range.
R is the upper (ending) limit of the range.
Both limits are included. For example, if L = 1 and R = 10, check every integer from 1 through 10.
A Strong number is a number equal to the sum of the factorials of its digits. The factorial of a digit d is the product of all positive integers from 1 through d; by definition, 0! = 1.

For example, 145 is Strong because 1! + 4! + 5! = 1 + 24 + 120 = 145.

PROGRAM:
import math
l, r = map(int, input().split())
ind = False
for i in range(l, r + 1):
    temp = i
    fact = 0
    while i > 0:
      digit = i % 10
      fact =fact+math.factorial(digit)
      i = i//10
    if fact==temp and temp!=0:
      ind=True
      print(temp , end=" ")
if ind == False:
  print("-1")


2.Given a positive integer N, find the digit that appears most often in its decimal representation. If multiple digits share the highest frequency, output the smallest of those digits.

PROGRAM:
n = input()
max_count = 0
answer = 0
for i in range(10):
    count = 0
    for digit in n:
      if int(digit) == i:
          count += 1
    if count > max_count:
        max_count = count
        answer = i
print(answer)



3.Given two integers L and R, print every perfect number in the inclusive range from L to R.

A perfect number is a positive integer equal to the sum of its proper divisors. Proper divisors are the positive divisors of a number, excluding the number itself. For example, the proper divisors of 6 are 1, 2, and 3, and their sum is 6.
Input Format
A single line containing two integers, L and R, separated by a space.

L is the lower limit of the range.
R is the upper limit of the range.
Both limits are included when checking for perfect numbers.

PROGRAM:
L, R = map(int, input().split())
found = False
for num in range(L, R + 1):
    total = 0
    for i in range(1, num):
        if num % i == 0:
            total += i
    if total == num:
        print(num, end=" ")
        found = True
if found == False:
    print("No perfect numbers")



4.Given a positive integer, find the largest digit that appears at least twice in its decimal representation. If no digit appears more than once, print -1.

Input Format
A single positive integer N

PROGRAM:
n = input()
largest = -1
for i in range(10):
    count = 0
    for digit in n:
        if int(digit) == i:
            count += 1
    if count >= 2:
        largest = i
print(largest)


5.Given a positive integer, repeatedly add its digits until only one digit remains. If that final digit is 1, the number is a Magic Number; otherwise, it is not a Magic Number.

Input Format
A single positive integer N.

Output Format
Print Magic Number if the final single digit is 1; otherwise, print Not a Magic Number.

Constraints
1 ≤ N ≤ 10^18

PROGRAM:
n = int(input())
while n >= 10:
    total = 0
    while n > 0:
        digit = n % 10
        total += digit
        n = n // 10
    n = total
if n == 1:
    print("Magic Number")
else:
    print("Not a Magic Number")


6.Given two integers N and K, find the smallest positive integer strictly greater than N that has exactly K positive divisors.

For example, the divisors of 14 are 1, 2, 7, and 14, so 14 has exactly four positive divisors.

Input Format
A single line containing two space-separated integers N and K.

Output Format
Print the smallest integer greater than N that has exactly K positive divisors.

Constraints
1 ≤ N ≤ 1,000,000
2 ≤ K ≤ 20
The answer fits in a signed 64-bit integer.

PROGRAM:
n, k = map(int, input().split())
num = n + 1
while True:
    count = 0
    for i in range(1, int(num ** 0.5) + 1):
        if num % i == 0:
            if i == num // i:
                count += 1
            else:
                count += 2
    if count == k:
        print(num)
        break
    num += 1
