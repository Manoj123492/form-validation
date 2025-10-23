# user name validation
import re
username = input("enter the username:")
pattern=r"^[a-zA-Z][a-zA-Z0-9_.]{8,14}"
res=re.fullmatch(pattern, username)
if bool(res):
    print("Valid username")
else:
    print("Invalid username")


# phone number Validation
number=input("Enter the email:")
pattern=r"^[+91\s]*[6-9][0-9]{9}"
res=re.fullmatch(pattern, number)
if bool(res):
    print("Valid phone number")
else:
    print("Invalid phone number")
    
    
# Email Validation
email=input("Enter the Email")
pattern=r"^[a-zA-Z0-9]+@[a-zA-Z0-9]+\.[a-zA-Z]{2,}"
res=re.fullmatch(pattern,email)
if bool(res):
    print("Valid email")
else:
    print("Invalid email")


# Date Validation 
date=input("Enter the Date:")
pattern=r"^(0[1-9]|[12][0-9]|3[01])/(0[1-9]|1[0-2])/[0-9]{4}"
res=re.fullmatch(pattern,date)
if bool(res):
    print("Valid date")
else:
    print("Invalid date")




#password Validtion
import re
password = input("Enter your password: ")
pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!])[A-Za-z\d@#$%^&+=!]{8,}$"
res = re.fullmatch(pattern, password)
if res:
    print("Valid password")
else:
    print("Invalid password")
    