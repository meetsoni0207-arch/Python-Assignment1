
str1=str(input("Enter string-1:"))
str2=str(input("Enter string-2:"))

n_str1=str2[:2]+str1[2:] 
n_str2=str1[:2]+str2[2:]

f_str=n_str1+" "+n_str2
print("Final string:",f_str)
