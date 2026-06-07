# If -else


# 1. Positive or Negative
num = int(input("Enter number: "))
if num >= 0:
    print("Positive")
else:
    print("Negative")

# 2. Even or Odd
num = int(input("Enter number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 3. Greater Between Two Numbers
a = int(input())
b = int(input())
if a > b:
    print(a)
else:
    print(b)

# 4. Eligible to Vote
age = int(input())
if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")

# 5. Divisible by 5
num = int(input())
if num % 5 == 0:
    print("Divisible")
else:
    print("Not Divisible")

# 6. Leap Year
year = int(input())
if year % 4 == 0:
    print("Leap Year")
else:
    print("Not Leap Year")

# 7. Vowel or Consonant
ch = input()
if ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")

# 8. Largest Among Three Numbers
a = int(input())
b = int(input())
c = int(input())
if a > b and a > c:
    print(a)
elif b > c:
    print(b)
else:
    print(c)

# 9. Grade Assignment
marks = int(input())
if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 50:
    print("C")
else:
    print("Fail")

# 10. Number Within Range 1 to 100
num = int(input())
if 1 <= num <= 100:
    print("Within Range")
else:
    print("Out of Range")



# For loops


# 1. Print Numbers 1 to 10
for i in range(1, 11):
    print(i)

# 2. Print Numbers 10 to 1
for i in range(10, 0, -1):
    print(i)

# 3. Print Even Numbers 1 to 20
for i in range(2, 21, 2):
    print(i)

# 4. Print Odd Numbers 1 to 20
for i in range(1, 21, 2):
    print(i)

# 5. Sum of Numbers 1 to 100
s = 0
for i in range(1, 101):
    s += i
print(s)

# 6. Multiplication Table
n = int(input())
for i in range(1, 11):
    print(n, "x", i, "=", n*i)

# 7. Star Pattern
for i in range(1, 6):
    print("*" * i)

# 8. Print Each Character of String
name = input()
for ch in name:
    print(ch)

# 9. Factorial Using For Loop
n = int(input())
fact = 1
for i in range(1, n+1):
    fact *= i
print(fact)

# 10. Reverse Star Pattern
for i in range(5, 0, -1):
    print("*" * i)



# While loops


# 1. Print Numbers 1 to 10
i = 1
while i <= 10:
    print(i)
    i += 1

# 2. Print Numbers 10 to 1
i = 10
while i >= 1:
    print(i)
    i -= 1

# 3. Print Even Numbers 1 to 20
i = 2
while i <= 20:
    print(i)
    i += 2

# 4. Print Odd Numbers 1 to 20
i = 1
while i <= 20:
    print(i)
    i += 2

# 5. Sum of Numbers 1 to 100
i = 1
s = 0
while i <= 100:
    s += i
    i += 1
print(s)

# 6. Multiplication Table Using While Loop
n = int(input())
i = 1
while i <= 10:
    print(n, "x", i, "=", n*i)
    i += 1

# 7. Count Digits in Number
num = int(input())
count = 0
while num > 0:
    count += 1
    num //= 10
print(count)

# 8. Reverse a Number
num = int(input())
rev = 0
while num > 0:
    rev = rev * 10 + num % 10
    num //= 10
print(rev)

# 9. Factorial Using While Loop
n = int(input())
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print(fact)

# 10. Password Check
password = "1234"
user = input("Enter Password: ")
while user != password:
    user = input("Wrong Password. Try Again: ")
print("Access Granted")