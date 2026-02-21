from ff import *
counter=0
for i in begum:
    print(type(i))
    lasti=str(i)
    print(type(lasti))
    with open("yeni.txt", "a", encoding="utf-8") as f:
        f.write(lasti + "\n")
    try:
        x=i["status"]

        if x.startswith("big"):
            counter+=1
            try:
                f = open("yeni.txt", "x")
            except:
                print("you have already .....")
        else:
            pass
    except:
        pass
    print(counter)

