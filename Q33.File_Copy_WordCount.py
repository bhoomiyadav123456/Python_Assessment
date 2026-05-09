"""Q33. Create a program that copies contents from one file to another and displays the total number of words
copied."""
from Top_Word_Frequencies import Words


source = open("source.txt", "r")
content = source.read()

copy = open("copy.txt", "w")
copy.write(content)

words = len(content.split())

print("Total Words Copied: - Q33.File_Copy_WordCount.py:14", words)

source.close()
copy.close()


//Output:
Total Words Copied: 100

    