try:
    f = open("b.txt","x")
except:
    print("you have already .....")
for i in range(20):

    with open("b.txt","a", encoding="utf-8") as f:
        f.write("begüm" )

f = open("b.txt","r", encoding="utf-8")
print(f.read())
ary=[]
str= "begümbegümbegümbegümbegümbegümbegümbegümbegümbegümbegümbegümbegümbegümbegümbegümbegümbegümbegümbegüm"
newstr=str.split("")
for i in newstr:
    print(i)
    #https://freedict.org/freedict-database.json