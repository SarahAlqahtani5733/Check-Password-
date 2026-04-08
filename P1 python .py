attempts = 0
while attempts < 3:
    password = input("Enter your password: ")
    
    length_valid = len(password) >= 8
    has_upper = has_lower = has_digit = has_special = False

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        else:
            has_special = True
    if length_valid and has_upper and has_lower and has_digit and has_special:
        print("Strong Password;)")
        break
    else:
        print("Missing")
        if not length_valid:
            print("-At least 8 characters")
        if not has_upper:
            print("-Uppercase letter")
        if not has_lower:
            print("-Lowercase letter")
        if not has_digit:
            print("-Digit")
        if not has_special:
            print("-Special characters")
        attempts += 1
        if attempts < 3:
            print("Try agai:)\n")
        else:
            print("Too many attempts! Try again later:(")
            
            
            
            
            
            
            
            