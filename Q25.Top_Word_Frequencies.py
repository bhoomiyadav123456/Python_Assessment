"""Q25. Store word frequencies from a text file into a dictionary and display the top five most frequently used words."""
file = open("text.txt", "r")
text = file.read().lower().split()

freq = {}

for word in text:
    freq[word] = freq.get(word, 0) + 1

sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)

print("Top 5 Words: - Q25.Top_Word_Frequencies.py:12")
for word in sorted_words[:5]:
    print(word)

file.close()


//Output:
Top 5 Words:
('the', 10)
('and', 8)
('to', 7)
('of', 6)
('a', 5)    