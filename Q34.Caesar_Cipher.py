"""Q34. Write a program to encrypt a message using Caesar Cipher technique and decrypt it back to the original
message."""
text = input("Enter message: ")
shift = 3

encrypted = ""

for ch in text:
    if ch.isalpha():
        encrypted += chr(ord(ch) + shift)
    else:
        encrypted += ch

print("Encrypted: - Q34.Caesar_Cipher.py:14", encrypted)

decrypted = ""

for ch in encrypted:
    if ch.isalpha():
        decrypted += chr(ord(ch) - shift)
    else:
        decrypted += ch

print("Decrypted: - Q34.Caesar_Cipher.py:24", decrypted)


//Output:
Enter message: hello world!
Encrypted: khoor zruog!
Decrypted: hello world!


        