List Access
Max Score: 2

Given a list of integers and a zero-based index, print the element at that index.

Input format

The first line contains an integer N, the number of elements.
The second line contains N space-separated integers.
The third line contains an integer K, the index to access.
Output format

Print the element at index K.
Constraints

1 ≤ N ≤ 1000
-10^9 ≤ list element ≤ 10^9
0 ≤ K < N
Example 1
Input:

5
10
20
30 
40
50
2
Output:

30
Example 2
Input:

3
-4
0
7
0
Output:

-4
n=int(input())
lis=[]
for i in range(0,n):
  lis.append(int(input()))
index= int(input())
print(lis[index])

List Operations
Max Score: 2

Given a list of integers, perform these operations in order:

Add the given value to the end of the list.
Insert another value at the specified position. Positions are zero-based, so position 0 is the beginning of the list.
Remove the first occurrence of the given value.
Print the list after all three operations, with its values separated by spaces.

Input format
The first line contains an integer N, the number of values in the initial list.
The second line contains N space-separated integers.
The third line contains the value to add to the end.
The fourth line contains two integers: the value to insert and its position.
The fifth line contains the value to remove.
Output format
Print the resulting list as space-separated integers.

Constraints
1 ≤ N ≤ 100
Each list value and operation value is between -10⁹ and 10⁹.
The insertion position is between 0 and N + 1, inclusive.
The value to remove is guaranteed to be in the list when the removal operation is performed.
Example
Input:

3
1 2 3
4
9 1
2
Output:

1 9 3 4
The list becomes [1, 2, 3, 4] after adding 4, then [1, 9, 2, 3, 4] after inserting 9 at position 1. Removing the first 2 gives the outp
n = int(input())
li = list(map(int, input().split()))
add = int(input())
li.append(add)
value, pos = map(int, input().split())
li.insert(pos, value)
remove = int(input())
li.remove(remove)
print(*li)

Array Editing
Max Score: 2

Given an array, perform exactly one operation: delete an element at a specified index, or update the element at that index with a new value. Indices are zero-based, so the first element is at index 0.

Input
The first line contains an integer n, the number of elements.
The second line contains n space-separated integers.
The third line contains an operation and an index:
D i deletes the element at index i.
U i x replaces the element at index i with x.
Output
Print the resulting array as space-separated integers. If deleting the element leaves the array empty, print EMPTY.

Constraints
1 ≤ n ≤ 100
0 ≤ i < n
Array values and x are integers in the range -10^9 to 10^9.
The operation is either D or U.
Examples
Input

5
10 20 30 40 50
D 2
Output

10 20 40 50
Input

4
3 6 9 12
U 1 25
Output

3 25 9 12

n=int(input())
li=list(map(int,input().split()))
operation =input().split()
if operation[0]=='D':
  index=int(operation[1])
  li.pop(index)
elif operation[0]=='U':
  ind=int(operation[1])
  value=int(operation[2])
  li[ind]=value
if len(li)==0:
  print("EMPTY")
else:
  print(*li)

List Arithmetic
Max Score: 2

Given five integers, calculate their sum and product using a loop. Read the numbers into a list, then visit each element to update both results.

Input format
One line containing five space-separated integers.

Output format
Print the sum on the first line and the product on the second line.

Constraints
Each input integer is between -100 and 100, inclusive.
Use a 64-bit integer type for the product.
Examples
Input

1 2 3 4 5
Output

15
120
Input

-1 2 -3 4 -5
Output

-3
-120

li=list(map(int,input().split()))
summ=0
prod=1
for i in li:
  summ+=i
  prod*=i 
print(summ)
print(prod)

Even Odd Count
Max Score: 2

Given a list of integers, count how many are even and how many are odd. The number 0 is considered even.

Input Format
The first line contains an integer N, the number of integers.
The second line contains N space-separated integers.
Output Format
Print two integers separated by a space: the number of even integers, followed by the number of odd integers.

Constraints
1 ≤ N ≤ 1000
-10^9 ≤ A[i] ≤ 10^9
Sample
Input

5
1 2 3 4 6
Output

3 2
n= int(input())
li=list(map(int,input().split()))
even=0
odd=0
for i in li:
  if i%2==0:
    even+=1 
  else:
    odd+=1 
print(even,odd)
Sign Counts
Max Score: 2

Given a list of integers, count how many are positive, how many are negative, and how many are zero.

Input Format
The first line contains an integer N, the number of values.
The second line contains N space-separated integers.
Output Format
Print three space-separated integers: the number of positive values, the number of negative values, and the number of zeros, in that order.

Constraints
1 ≤ N ≤ 1000
-10^9 ≤ value ≤ 10^9
Examples
Input

5
1 -2 0 3 -4
Output

2 2 1
Input

4
-8 -1 -5 -3
Output

0 4 0
n= int(input())
li=list(map(int,input().split()))
pos=0
neg=0
zero=0
for i in li:
  if i>0:
    pos+=1 
  elif i<0:
    neg+=1 
  else:
    zero+=1 
print(pos,neg,zero)

Even and Odd
Max Score: 2

Given a list of integers, separate the numbers into even and odd lists. Preserve the original order of the numbers within each list.

Input
The first line contains an integer N, the number of integers.
The second line contains N space-separated integers.
Output
Print two lines:

Even: followed by the even numbers in their original order.
Odd: followed by the odd numbers in their original order.
If it is empty, print NONE after its label.

Constraints
1 ≤ N ≤ 1000
-10^9 ≤ each integer ≤ 10^9
Example
Input

6
1 2 3 4 5 6
Output

Even: 2 4 6
Odd: 1 3 5
Input

1
-7
Output

Even: NONE
Odd: -7

n= int(input())
li=list(map(int,input().split()))
even=[]
odd=[]
for i in li:
  if i % 2 == 0:
    even.append(i) 
  else:
    odd.append(i)


if len(even)==0:
  print("Even: NONE")
else:
  print("Even:",*even)
if len(odd)==0:
  print("Odd: NONE")
else:
  print("Odd:",*odd)
Count List Items
Max Score: 2

Given a line of space-separated integers, determine how many values it contains without using the len() function. Count the items by iterating through them. An empty line represents an empty list.

Examples

Input: 4 8 15 16 23 42 → Output: 6
Input: 7 -2 0 11 → Output: 4
Input: (empty line) → Output: 0

n=list(map(int,input().split()))
count=0
for i in n:
  if i!=" " and i!="\t":
    count+=1
print(count)

List Extremes
Max Score: 2

Given a list of integers, find its largest and smallest elements without using max() or min(). Scan the list to determine both values.

Input format
The first line contains an integer n, the number of elements. The second line contains n space-separated integers.

Output format
Print the largest element followed by the smallest element, separated by a space.

Example
Input:

5
3 8 -2 4 1
Output:

8 -2

size=int(input())
li=list(map(int,input().split()))
maxx=float('-inf')
minn=float('inf')
for i in range(1,size):
  if li[i]>maxx:
    maxx=li[i]
  if li[i]<minn:
    minn=li[i]
print(maxx,minn)
Second Largest
Max Score: 2

Given a list of integers, find its second-largest distinct value without using any sorting function. If the list contains fewer than two distinct values, output NONE.

Input
The first line contains an integer n, the number of elements. The second line contains n space-separated integers.

Output
Print the second-largest distinct value, or NONE if it does not exist.

Examples
Input:

6
4 9 2 9 7 7
Output:

7
Input:

4
5 5 5 5
Output:

NONE

size=int(input())
li=list(map(int,input().split()))
maxx=li[0]
fst=0
sec=0
for i in li:
  if i >maxx:
    fst=i 
    sec=fst
if sec!=0:
  print(sec)
else:
  print("NONE")
Manual Reversal
Max Score: 2

Given a list of integers, print its elements in reverse order. Do not use a built-in reverse() method or slicing to reverse the list; rearrange or access the elements manually.

Input format: The first line contains an integer n, the number of elements. The second line contains n space-separated integers.

Output format: Print the elements in reverse order, separated by spaces.

Example 1
Input:

5
1 2 3 4 5
Output:

5 4 3 2 1
Example 2
Input:

4
8 -2 8 0
Output:

0 8 -2 8
Constraints: 1 ≤ n ≤ 1000
size=int(input())
li=list(map(int,input().split()))
start=0
end=size-1
while(start<end):
  li[start], li[end]=li[end],li[start]
  start+=1 
  end-=1 
print(*li)
Remove Elements
Max Score: 2

Given a list of integers and a target integer, remove every occurrence of the target while keeping the remaining elements in their original order.

Input format: The first line contains an integer n, the number of list elements. The second line contains n space-separated integers. The third line contains the target integer.

Output format: Print the remaining elements, separated by spaces. If no elements remain, print an empty line.

Example:

Input:
6
2 3 2 4 2 5
2

Output:
3 4 5

size=int(input())
li=list(map(int,input().split()))
element=int(input())
list2=[]

for i in li:
  if element!=i:
    list2.append(i)
print(*list2)

Number Split
Max Score: 2

Given a list of integers, separate the positive numbers from the negative numbers. Keep the original order within each group. Ignore zeros.

Input: The first line contains an integer N, the number of values. The second line contains N space-separated integers.

Output: Print the positive numbers on the first line and the negative numbers on the second line, separated by spaces. If a group is empty, print a blank line for it.

Example:

Input:
6
4 -2 0 7 -5 -1

Output:
4 7
-2 -5 -1
size= int(input())
li=list(map(int,input().split()))
pos=[]
neg=[]
for i in li:
  if i <0:
    neg.append(i)
  if i>0:
    pos.append(i)
if len(pos)!=0:
  print(*pos)
else:
  print("")
if len(neg)!=0:
  print(*neg)
else:
  print("")

Merge Lists
Max Score: 2

Given two lists of integers, create a new list containing all elements of the first list followed by all elements of the second list. Preserve the order of the elements. Do not use extend(); add the elements individually, for example by appending them in a loop.

Input
The first line contains two integers, n and m, the lengths of the lists.
The second line contains n integers for the first list.
The third line contains m integers for the second list. If a list is empty, its line may be blank.
Output
Print the merged list as space-separated integers. If both lists are empty, print a blank line.

Example
Input:

3 2
1 2 3
4 5
Output:

1 2 3 4 5
Another example:

2 0
7 8

Output:

7 8






