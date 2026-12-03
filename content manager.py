with open("content.txt","a") as file:
    content=file.write("\nhi this is new content")

with open("content.txt","r") as file:
    content=file.read()
    print(content)
print(file.closed)