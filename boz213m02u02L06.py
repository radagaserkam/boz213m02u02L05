
# m02u02L06

word = input("Bulmak istediginiz sozcugu girin: ").upper()
strn = input("Aramak istediginiz stringi girin: ").upper()

bulundu = True
start = 0

for char in word:
    position = strn.find(char, start)

    if position == -1:
        bulundu = False
        break

    start = position + 1

if bulundu:
    print("Evet")
else:
    print("Hayir")
