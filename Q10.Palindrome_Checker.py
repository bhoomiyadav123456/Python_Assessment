"""Q10. Write a program to check whether a given string is a palindrome after removing spaces, punctuation marks,
and converting all characters to lowercase."""
import string

text = input("Enter string: ")

clean = ""

for ch in text:
    if ch.isalnum():
        clean += ch.lower()

if clean == clean[::-1]:
    print("Palindrome - Q10.Palindrome_Checker.py:14")
else:
    print("Not Palindrome - Q10.Palindrome_Checker.py:16")

//Output:
//Enter string: A man, a plan, a canal, Panama
//Palindrome - Q10.Palindrome_Checker.py:20 