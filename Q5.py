string=str(input("Enter a string:"))
if len(string)>=3:
    if string.endswith("ing"):
        string+="ly"
    else:
        string+="ing"

print("New String:",string)
