"""import re

email=input("Enter your email: ").strip()

if re.search(r"^\w+@(\w+\.)?\w+\.com$",email,re.IGNORECASE):
    print("valid")
else:
    print("invalid")    


symbols used in regular expressions and there meaning
^ matches the start of the string
$ matches end of the string 
[] set of chars
[^] complementing the set
\d decimal digit
\D not \d
\s white space chacter
\S not \s
\w word char eg numbers and underscores
\W not \w
re.match same as re.searchbut here we dont add a ceret symnbol 
re.fullmatch no need for a $ at the end
A|B either A or B
(...) a group
(?:..) non capturing version
 
import re
name=input("what is your name:")
if matches := re.search(r"^(.+), *(.+)$", name):

    name=matches.group(2)+""+ matches.group(1)
print(f"Hello , {name}")    
name=input("what is your name:").strip()
if "," in name:

   first ,last =name.split(", ")
   name=f"{first} {last}"
print(f"Hello, { name}")   """

import re
url =input("url:").strip()
print(url)
#username=url.removeprefix("https://twitter.com/","")
#username=re.sub(r"^(https?://)?(www\.)?twitter\.com/","",url)

if matches:=re.search(r"^https?://(?:www\.)?twitter\.com/([a-z0-9_]+)$",url,re.IGNORECASE)

   print("user name:", matches.group(1))