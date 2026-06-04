def unique(l1):
    un=[]
    for i in l1:
        if i not in un:
            un.append(i)
    return un
num=[1,2,3,2,1,4,5,7,4,7,8]
print("Unique list:",unique(num))
