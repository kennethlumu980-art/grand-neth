import secrets as sec # for security secrets is a better take than random
import string as str
import sys
pool=str.ascii_letters + str.digits + "!@#$%^&*"   #this builds a pool of allowed characters upper, lower numbers and symbols
length =int(sys.argv[1]) if len(sys.argv)==2 else 12 # if a use doesnot enter anything it set the length of the password to a default 12
password="".join(sec.choice(pool) for _ in range(length)) # picks a random char and joins length times and joins it to one string 
print(password) # prints a finished password to the screeen
