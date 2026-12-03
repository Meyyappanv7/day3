#match()
import re
'''pattern=r'hello'
text="hello world"
match=re.match(pattern,text)
if match:
    print("found")
else:
    print("not found")'''

#search()
'''pattern=r'\D+'
text="i have  files"
match=re.search(pattern,text)
if match:
    print("found:",match.group())
else:
    print("not found")

pattern=r'\d+'
text="i have 1000 files"
match=re.search(pattern,text)
if match:
    print("found:",match.group())
else:
    print("not found")'''

#findall
'''pattern=r'\d+'
text="i have 100 files and 80 files completed"
match=re.findall(pattern,text)
if match:
    print("found:",match)
else:
    print("not found")'''

'''pattern=r'\D+'
text="i have 100 files and 80 files completed"
match=re.findall(pattern,text)
if match:
    print("found:",match)
else:
    print("not found")'''


#finditer
pattern=r'\b files \b'
text="i have 100 files and 80 files completed"
matches=re.finditer(pattern,text)
for files in matches:
    print(files.group())