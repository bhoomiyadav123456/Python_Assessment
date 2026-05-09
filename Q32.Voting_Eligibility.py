"""Q32. Write a Python program that validates user age for voting eligibility and handles invalid numeric and
non-numeric inputs gracefully."""
try:
    age = int(input("Enter age: "))

    if age >= 18:
        print("Eligible for Voting - Q32.Voting_Eligibility.py:7")
    else:
        print("Not Eligible - Q32.Voting_Eligibility.py:9")

except ValueError:
    print("Invalid Input - Q32.Voting_Eligibility.py:12")

    //Output:
//Enter age: 20
//Eligible for Voting - Q32.Voting_Eligibility.py:16 