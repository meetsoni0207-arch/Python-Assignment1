num=[1,2,4,5,63,56,2,4,63,90,90,5]

freq={}
for i in num:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1

print("List of numbers with frequency:",freq)
