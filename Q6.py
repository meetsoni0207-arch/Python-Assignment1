st=str(input("Enter a string:"))
not_p=st.find("not")
poor_p=st.find("poor")

if not_p!=-1 and poor_p!=-1 and not_p<poor_p:
    st=st[:not_p] + "good"+st[poor_p+4:]
print("New string:",st)
