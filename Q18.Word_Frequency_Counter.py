"""Q18. Develop a frequency counter that stores occurrence of each word from a paragraph into a dictionary and
displays the most repeated word."""
text = input("Enter paragraph: ").lower().split()

freq = {}

for word in text:
    freq[word] = freq.get(word, 0) + 1

print(freq)

max_word = max(freq, key=freq.get)
print("Most Repeated Word: - Q18.Word_Frequency_Counter.py:13", max_word)


//Output:
Enter paragraph: Hello world hello
{'hello': 2, 'world': 1}
Most Repeated Word: hello
