name = input()
english = int(input())
maths = int(input())
science = int(input())
social_studies = int(input())
computer_science = int(input())
total = english + maths + science + social_studies + computer_science
average = total / 5
print(f"Student Name: {name}")
print(f"Total Marks: {total}")
print(f"Average Marks: {average:.2f}")
