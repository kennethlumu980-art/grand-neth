#check whether the email and phone number is valid or not
import re
email_pattern=r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
phone_pattern= r"(\+256|0)?7\d{8}"
email=input("Enter your email: ").strip()
phone=input("Enter your phone number: ").strip()
print("Email valid:", bool(re.fullmatch(email_pattern,email)))
print("Phone valid:", bool(re.fullmatch(phone_pattern,phone)))