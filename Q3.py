

sentence=str(input("Enter a sentence:"))
words=sentence.split()
w_count={}

for word in words:
    if word in w_count:
        w_count[word]+=1
    else:
        w_count[word]=1

print("Ocuurence of each word in sentence:")
for word,count in w_count.items():
    print(word,":",count)
