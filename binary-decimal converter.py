
#jaka soustava?: -> v jaske soustave je vase cislo

def counter2(newnumber):
    newnumber = int(newnumber)
    while newnumber > 0:
        answer.insert(0, newnumber % 2)
        newnumber = newnumber // 2
    if answer == 0:
        answer.append(0)
    print(answer)

def counter10(newnumber):
    list2 = list(newnumber)
    list2.reverse()
    index = 0
    for digit in list2:
        answer.append(int(digit) * (2 ** index))
        index += 1
    print(sum(answer))

while True:
    system = input("jaka soustava?: ")
    system = int(system)
    number = input("vase cislo: ")

    answer = []
    list2 = []

    if system == 10:
        counter2(number)
    elif system == 2:
        counter10(number)
    elif system != 10 or system != 2:
        break

