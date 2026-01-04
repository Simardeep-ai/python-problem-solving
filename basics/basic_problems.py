# 1. Print numbers from 0 to 10 using while loop
i = 0
while i <= 10:
    print(i)
    i += 1


# 2. Check whether a number is even or odd
n = int(input("Enter your number: "))
if n % 2 == 0:
    print(n, "is an even number.")
else:
    print(n, "is an odd number.")


# 3. Find sum of numbers from 0 to 10
i = 0
total = 0
while i <= 10:
    total += i
    i += 1
print("Sum:", total)


# 4. Print multiplication table of a number
n = int(input("Enter the number: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# 5. Check whether a number is prime
n = int(input("Enter the number: "))
if n > 1:
    for i in range(2, n):
        if n % i == 0:
            print(n, "is not a prime number.")
            break
    else:
        print(n, "is a prime number.")
else:
    print(n, "is not a prime number.")


# 6. Reverse a number (using string method)
num = input("Enter a number: ")
num = num[::-1]
print("Reversed number:", num)


# 7. Count number of digits in a number
num = int(input("Enter a number: "))
count = 0
while num > 0:
    count += 1
    num //= 10
print("Digits:", count)


# 8. Find the largest of three numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

# Simple calculator program
if a > b and a > c:
    print(a, "is the largest number.")
elif b > a and b > c:
    print(b, "is the largest number.")
else:
    print(c, "is the largest number.")

a = int(input("Enter your first no:"))
b = int(input("Enter your second no:"))
work = input("Enter what to do *,+ ,- or / : ")

if work=="+":
    sum = a+b
    print("Sum:",sum)

if work=="*":
    product = a*b
    print("product:",product)

if work=="-":
    minus = a-b
    print("minus:",minus)

if b!=0:
    if work=="/":
        division=a/b
        print("divison:",division)
else:
    print("Can't divide by zero.")        

# Fibonacci series up to n terms
n = int(input("Enter number of terms: "))
a = 0
b = 1
print("Fibonacci series:")

for i in range(n):
    print(a)
    c = a + b
    a = b
    b = c

# Sum of digits of a number
num = int(input("Enter a number: "))
total = 0
while num > 0:
    total += num % 10
    num //= 10

print("Sum of digits:", total)

# Count vowels in a string
text = input("Enter a string: ")
count = 0
for ch in text:
    if ch in "aeiouAEIOU":
        count += 1

print("Number of vowels:", count)
