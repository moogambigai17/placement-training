1.Given a string, find its length without using the len() function. Count every character, including spaces and symbols. You may use a loop and a counter.

A minus sign is just another character. For example, the string -123 has length 4.

PROGRAM:
string= input()
count=0
for c in string:
  count+=1
print(count)


2.Given a non-empty string, print its first, middle, and last characters in that order. Use indexing to access the characters.

For the middle character, use index length // 2. This selects the right-middle character when the string has an even number of characters.

PROGRAM:
string = input()
print(string[0],end=" ")
length=len(string)
mid=string[length//2]
print(mid,end=" ")
print(string[-1],end=" ")


3.Given a string, produce the same string with its characters in the opposite order.

PROGRAM:
s=input()
print(s[::-1])


4.Given a string, print its characters in reverse order. For example, hello becomes olleh.

Important: Do not use slicing or any built-in reverse function. You can solve the problem by visiting the characters from the last position to the first and adding each character to the result.

PROGRAM:
s=input()
rev=""
for ch in s:
  rev=ch+rev
print(rev)


5.Given a string and a non-zero step value, print the characters selected by moving through the string in steps of that size.

For a positive step, begin at the first character and move toward the end. For a negative step, begin at the last character and move toward the beginning. If the step is greater than the string length, only the starting character is selected.
Constraints
1 ≤ T ≤ 100
1 ≤ length of S ≤ 1000
S contains only lowercase English letters.
-1000 ≤ K ≤ 1000, and K ≠ 0.

PROGRAM:
time=int(input())
for i in range(1,time+1):
  string,step = input().split()
  step=int(step)
  print(string[::step])


6.Given a line of text, count how many English vowels and consonants it contains. Treat uppercase and lowercase letters the same. The vowels are a, e, i, o, u; every other English letter is a consonant. Ignore spaces, digits, and punctuation.

PROGRAM:
s = input()
vow= 0
conso= 0
for ch in s:
    if ch.lower() in "aeiou":
        vow += 1
    elif ch.isalpha():
        conso+= 1

print(vow, conso)


7.Given a line of text, count its uppercase letters, lowercase letters, digits, and special characters.

A special character is any character that is not an English letter or a digit. Spaces count as special characters.

PROGRAM:
text=input()
up=0
lc=0
dig=0
spc=0
for ch in text:
  if ch.isupper():
    up+=1 
  elif ch.islower():
    lc+=1 
  elif ch.isdigit():
    dig+=1 
  else:
    spc+=1 
print(up)
print(lc)
print(dig)
print(spc)


8.Given a line containing English letters and spaces, output the string in uppercase, lowercase, and title case, in that order.

For title case, capitalize the first letter of each space-separated word and make its remaining letters lowercase. Preserve the original spaces between words.

PROGRAM:
string=input()
print(string.upper())
print(string.lower())
print(string.title())


9.Given a string and two characters, replace every occurrence of the first character with the second character. Print the resulting string.

PROGRAM:
s = input()
old = input()
new = input()
print(s.replace(old,new))


10.Given a string and a character, determine how many times that character appears in the string. Count characters by examining the string one character at a time; do not use a built-in count() function. The comparison is case-sensitive.

PROGRAM:
s = input()
ch = input()
count = 0
for i in s:
    if i == ch:
        count += 1
print(count)


11.Given two non-empty strings, text and pattern, determine whether pattern appears as a consecutive sequence of characters in text. Do not use the in operator or a built-in substring search function.
Constraints
Both strings contain only lowercase English letters.
1 ≤ length of text ≤ 1000
1 ≤ length of pattern ≤ 1000

PROGRAM:
text = input()
pattern = input()
found = False
for i in range(len(text) - len(pattern) + 1):
  if text[i:i+len(pattern)]== pattern:
    found = True
    break
if found:
    print("YES")
else:
    print("NO")


12.Given two strings, determine whether they are exactly equal. The comparison is case-sensitive: strings are equal only if they have the same length and the same character at every position.

PROGRAM:
s1 = input()
s2 = input()
if s1 == s2:
    print("Equal")
else:
    print("Not Equal")


13.Given several test cases, convert strings into their ASCII values or convert ASCII values back into characters. Use the equivalent of ord() to find a character’s ASCII value and chr() to convert an ASCII value into a character.

Each test case has one of two operations:

ENCODE: Print the ASCII value of each character in the given string, separated by spaces.
DECODE: Convert the given ASCII values into characters and print the resulting string

PROGRAM:
t = int(input())
for i in range(1,t+1):
    operation = input()
    if operation == "ENCODE":
      string= input()
      for ch in string:
          print(ord(ch), end=" ")
      print()
    else:
      asciivalue= list(map(int,input().split()))
      for a in asciivalue:
        print(chr(a),end="")
    print()



14.Given one line of text, remove all ordinary space characters ( ) from the beginning and end of the line. Do not remove or change spaces between words. Do not use strip() or equivalent trimming functions.

PROGRAM:
s = input()

start = 0
end = len(s) - 1

while start < len(s) and s[start] == " ":
    start = start + 1

while end >= start and s[end] == " ":
    end = end - 1

print(s[start:end+1])
