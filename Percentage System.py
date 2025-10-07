print ("Enter Marks Obtained in Your 5 Subjects: ")

mark1 = int(input())
mark2 = int(input())
mark3 = int(input())
mark4 = int(input())
mark5 = int(input())

tot = mark1 + mark2 + mark3 + mark4 + mark5
avg = tot / 5
pge = (tot / 500) * 100
print (pge)

if pge >= 91 and pge <= 100:
    print ("Grade A1")
elif pge >= 81 and pge < 91:
    print ("Grade A2")
elif pge >= 71 and pge < 81:
    print ("Grade B1")
elif pge >= 61 and pge < 71:
    print ("Grade B2")
elif pge >= 51 and pge< 61:
    print ("Grade C1")
elif pge >= 41 and pge < 51:
    print ("Grade C2")
elif pge >= 33 and pge < 41:
    print ("Grade D")
elif pge >= 21 and pge < 33:
    print ("Grade E1")
elif pge >= 0 and pge < 21:
    print ("Grade E2")