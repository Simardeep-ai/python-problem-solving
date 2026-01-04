# 1. Reverse a string
text = input("Enter a string: ")
print("Reversed:", text[::-1])


# 2. Check palindrome string
text = input("Enter a string: ")
if text == text[::-1]:
    print("Palindrome string")
else:
    print("Not a palindrome string")


# 3. Count vowels in a string
text = input("Enter a string: ")
count = 0
for ch in text:
    if ch in "aeiouAEIOU":
        count += 1
print("Vowels:", count)


# 4. Count words in a string
text = input("Enter a sentence: ")
words = text.split()
print("Number of words:", len(words))


# 5. Find length of string without len()
text = input("Enter a string: ")
count = 0
for ch in text:
    count += 1
print("Length:", count)
