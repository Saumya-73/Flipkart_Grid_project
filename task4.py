# Check basic password strength

password = input("Enter password: ")

if len(password) >= 8:
    print("Password Length: Strong")
else:
    print("Password Length: Weak")

if password.isalnum():
    print("Special Character: Missing")
else:
    print("Special Character: Present")