dict1={'a':20,'b':60,'c':12,'d':34,'e':8}

asc=dict(sorted(dict1.items(),key=lambda x:x[1]))

desc=dict(sorted(dict1.items(),key=lambda x:x[1],reverse=True))

print("Ascending order:",asc)
print("Descending order:",desc)
