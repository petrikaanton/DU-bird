import random

t = input("Zadaj slovo:")
j = int(input("z alebo do bird language  (0/1):"))
c = "b c d f g h j k l m n p q r s t v w x z"
v = "a", "e", "i", "o", "u", "y"
x=""
def translateto(t):
    trans=""
    l=0
    for i in range(0,len(t)):
        if l<len(t):
            if t[l] == " ":
                trans+=(" ")
                l+=1
            elif t[l] in c:
                x = random.choice(v)
                trans += (t[l]+x)
                l+=1
            else:
                trans+=(t[l]*3)
                l+=1
        else:
            pass
    return trans

def translatefrom(t):
    trans=""
    l=0
    for i in range(0,len(t)):
        if l<len(t):
            if t[l] == " ":
                trans+=(" ")
                l+=1
            elif t[l] in c:
                trans += (t[l])
                l += 2
            else:
                trans+=(t[l])
                l+=3
        else:
            pass
    return trans

if j == 0:
    print (translatefrom(t))
else:
    print (translateto(t))