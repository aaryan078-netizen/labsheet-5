words=("hello","python","sequence","tuple")
max_len=0
longest=""
for word in words:
    if len(word)>max_len:
        max_len=len(word)
        longest=word
    
print("Longest word in tuple:",longest)
print("Length of longest word:",max_len)