"""Q20. Create a file processing program that handles file not found errors and counts total words, lines, and
characters in a text file."""
try:
    file = open("sample.txt", "r")
    text = file.read()

    print("Lines: - Q20.File_Processing.py:7", len(text.splitlines()))
    print("Words: - Q20.File_Processing.py:8", len(text.split()))
    print("Characters: - Q20.File_Processing.py:9", len(text))

    file.close()

except FileNotFoundError:
    print("File not found - Q20.File_Processing.py:14")

    //Output:
//File not found - Q20.File_Processing.py:17
