#birinchi
temp = input("soz krting: ")
a = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

harflar = 0
probel = 0
son = 0

for harf in temp:
    if harf == " ":
        probel += 1
    elif harf in a:
        son += 1
    else:
        harflar += 1

print("harf:", harflar, " son: ", son, " probel: ", probel)

 # ikki

juft = 0
toq = 0

for i in range(1, son + 1):
    if i % 2 == 0:
        juft += i
    else:
        toq += i

print(f"Juftlar: {juft}, Toqlar: {toq}")

#uchinchi
import random

hey = "nnasubfbpibspiabfdiubpiubgisubgpiusbpiugbsiufbgaidufbvidafbvg[ier]]"

yashrlgan = random.choice(hey)

for harakat in range(1, 6):
    er = input(f"{harakat} Harf kiriting: ").lower()

    if er == yashrlgan:
        print(f"yaxshi, siz {harakat} ta urinishda topdingiz!")
        break
else:
    print(f" siz topa olmadingiz. To'g'ri javob: {yashrlgan}")

#tortinchi
#birinchi
temp = input("soz krting: ")
a = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

harflar = 0
probel = 0
son = 0

for harf in temp:
    if harf == " ":
        probel += 1
    elif harf in a:
        son += 1
    else:
        harflar += 1

print("harf:", harflar, " son: ", son, " probel: ", probel)

 # ikki

juft = 0
toq = 0

for i in range(1, son + 1):
    if i % 2 == 0:
        juft += i
    else:
        toq += i

print(f"Juftlar: {juft}, Toqlar: {toq}")

#uchinchi
import random

hey = "nnasubfbpibspiabfdiubpiubgisubgpiusbpiugbsiufbgaidufbvidafbvg[ier]]"

yashrlgan = random.choice(hey)

for harakat in range(1, 6):
    er = input(f"{harakat} Harf kiriting: ").lower()

    if er == yashrlgan:
        print(f"yaxshi, siz {harakat} ta urinishda topdingiz!")
        break
else:
    print(f" siz topa olmadingiz. To'g'ri javob: {yashrlgan}")

#tortinchi


