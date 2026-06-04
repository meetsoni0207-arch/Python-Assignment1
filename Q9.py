num=[45,3,456,90,11]
num=list(set(num))
num.sort()

if len(num)>=2:
    print("Second smallest number:",num[1])
else:
    print("Not enough numbers.")
