# Check-Password-
Check password code 
Description

This Python script checks the strength of a user’s password. It ensures that the password meets all of the following requirements:
	•	Minimum length of 8 characters
	•	Contains at least one uppercase letter
	•	Contains at least one lowercase letter
	•	Contains at least one digit
	•	Contains at least one special character (e.g., !@#$%^&*())

The user has 3 attempts to enter a valid password. After 3 failed attempts, the program terminates.

⸻

How It Works
	1.	The script initializes an attempt counter (attempts = 0).
	2.	It prompts the user to enter a password in a loop until the password meets all requirements or the attempts reach 3.
	3.	For each password entered:
	•	The script checks the length.
	•	It loops through each character to determine if it contains uppercase, lowercase, digit, and special characters.
	4.	If all conditions are met:
	•	It prints Strong Password;) and exits the loop.
	5.	If any condition is missing:
	•	It prints which conditions are missing.
	•	Increments the attempt counter.
	•	If the user has remaining attempts, it asks them to try again.
	•	Otherwise, it prints Too many attempts! Try again later:(.
  Example Usage
  Enter your password: hello123
Missing
-Uppercase letter
-Special characters
Try agai:)

Enter your password: Hello@123
Strong Password;)
  Requirements
	•	Python 3.x
	•	No external libraries needed

⸻

Notes
	•	The program ensures a strong password by enforcing multiple criteria.
	•	Users have 3 chances to set a valid password before the program exits.
	•	You can easily modify the password rules by changing the conditions in the code.
