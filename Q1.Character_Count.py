"""Q1. Write a Python program that accepts a paragraph from the user and calculates the number of uppercase
letters, lowercase letters, digits, spaces, and special characters. Display the result in descending order based on
frequency."""
paragraph = input("Enter a paragraph: ")

counts = {
    "Uppercase": 0,
    "Lowercase": 0,
    "Digits": 0,
    "Spaces": 0,
    "Special Characters": 0
}

for ch in paragraph:
    if ch.isupper():
        counts["Uppercase"] += 1
    elif ch.islower():
        counts["Lowercase"] += 1
    elif ch.isdigit():
        counts["Digits"] += 1
    elif ch.isspace():
        counts["Spaces"] += 1
    else:
        counts["Special Characters"] += 1

result = sorted(counts.items(), key=lambda x: x[1], reverse=True)

for item in result:
    print(item[0], ": - Q1.Character_Count.py:29", item[1])

    //Output:
    //Enter a paragraph: Hello World! 123
    //Uppercase : - Q1.Character_Count.py:33 2 