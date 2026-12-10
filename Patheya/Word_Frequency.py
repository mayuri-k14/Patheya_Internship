str=input("Enter a string: ")
str1=str.lower().split()
f={}

for word in str1:
    if word in f:
        f[word]+=1
    else:
        f[word]=1

print("Word frequency: ")

for word,count in f.items():
    print(word,":",count)

#OR
#for word in set(str1):
#    print(word,":",str1.count(word))