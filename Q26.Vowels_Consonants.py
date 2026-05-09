"""Q26. Write a program to separate vowels and consonants from a sentence and store them in different lists."""
sentence = input("Enter sentence: ").lower()

vowels = []
consonants = []

for ch in sentence:
    if ch.isalpha():
        if ch in 'aeiou':
            vowels.append(ch)
        else:
            consonants.append(ch)

print("Vowels: - Q26.Vowels_Consonants.py:14", vowels)
print("Consonants: - Q26.Vowels_Consonants.py:15", consonants)

//Output:
Enter sentence: Hello World
Vowels: ['e', 'o', 'o']
Consonants: ['h', 'l', 'l', 'w', 'r', 'l', 'd'] 
