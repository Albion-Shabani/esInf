import re

words = []
with open("./esInf10/license.txt") as file:
    text = file.read()
    words = re.findall(r"[a-z]+", text.lower())

n = int(input("inserisci n: "))

bigrammi = {}
for word in words:
    for i in range(len(word)-n+1):
        bg = word[i:i+n]

        if bg in bigrammi:
            bigrammi[bg] = bigrammi[bg] +1
        else:
            bigrammi[bg] = 1

top5 = (sorted(bigrammi.items(), key=lambda x: x[1], reverse=True))[:5]
print(top5)
