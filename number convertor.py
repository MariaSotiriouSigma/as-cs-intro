def bintodec(num):
    power = len(num) - 1
    res = 0
    for i in range(len(num)):
        res = res + int(num[i]) * 2 ** power
        power -= 1
    return res


def binpointtodec(num):
    decpoint = num.find(".")
    intpart = num[:decpoint]
    floatpart = num[decpoint + 1:]

    decintpart = bintodec(intpart)

    power = 1
    sumpoint = 0
    for i in floatpart:
        sumpoint += int(i) * 2 ** (-power)
        power += 1
    return decintpart + sumpoint


def bintodeccomplete(num):
    if "." in num:
        return binpointtodec(num)
    else:
        return bintodec(num)


def signedbintodec(num):
    if "." in num:
        sign = num[0]
        if sign == "0":
            return binpointtodec(num)
        else:
            flipped = ""
            for bit in num:
                if bit == "0":
                    flipped += "1"
                elif bit == "1":
                    flipped += "0"
                else:
                    flipped += "."
            extra = "0." + "0" * (len(flipped.split(".")[1]) - 1) + "1"
            result = binpointtodec(flipped) + binpointtodec(extra)
            return -result
    else:
        # Normal two's complement
        if num[0] == "1":
            flipped = "".join("0" if b == "1" else "1" for b in num)
            val = bintodec(flipped) + 1
            return -val
        else:
            return bintodec(num)


def dectobin(num):
    num = int(num)
    if num == 0:
        return "0"
    bits = []
    while num > 0:
        bits.append(str(num % 2))
        num //= 2
    return "".join(reversed(bits))


def decpointtobin(num):
    num = str(num)
    precision = 10
    if "." in num:
        pos = num.find(".")
        intpart = num[:pos]
        fracpart = float("0." + num[pos + 1:])
    else:
        intpart = num
        fracpart = 0.0

    intbin = dectobin(int(intpart))
    fracbin = ""

    for _ in range(precision):
        fracpart *= 2
        if fracpart >= 1:
            fracbin += "1"
            fracpart -= 1
        else:
            fracbin += "0"
        if fracpart == 0:
            break

    if fracbin:
        return intbin + "." + fracbin
    else:
        return intbin


def signeddectobin(num):
    num = float(num)
    if num >= 0:
        return decpointtobin(str(num))
    else:
        num = abs(num)
        positive = decpointtobin(str(num))
        flipped = ""
        for bit in positive:
            if bit == "0":
                flipped += "1"
            elif bit == "1":
                flipped += "0"
            else:
                flipped += "."
        if "." in flipped:
            pointpos = flipped.find(".")
            length = len(flipped) - pointpos - 1
            extrabit = "0." + "0" * (length - 1) + "1"
        else:
            extrabit = "1"
        result = binpointtodec(flipped) + binpointtodec(extrabit)
        return decpointtobin(str(result))


def bintohex(num, alphabet):
    hexlist = []
    hexres = ""
    num = num.replace(".", "")
    rem = len(num) % 4
    if rem != 0:
        num = "0" * (4 - rem) + num
    while len(num) > 0:
        group = num[:4]
        num = num[4:]
        decval = bintodec(group)
        if decval >= 10:
            hexres += alphabet[decval - 10]
        else:
            hexres += str(decval)
    return hexres


def hextobin(num, alphabet):
    num = num.upper()
    finalres = ""
    for ch in num:
        if ch in alphabet:
            val = alphabet.index(ch) + 10
        else:
            val = int(ch)
        part = dectobin(val)
        part = part.zfill(4)
        finalres += part
    return finalres


def hextodec(num):
    num = num.upper()
    alphabet = ["A", "B", "C", "D", "E", "F"]
    res = 0
    for ch in num:
        if ch in alphabet:
            val = 10 + alphabet.index(ch)
        else:
            val = int(ch)
        res = res * 16 + val
    return res


def dectohex(num, alphabet):

    num = int(num)
    if num == 0:
        return "0"
    remainders = []
    while num > 0:
        rem = num % 16
        remainders.append(rem)
        num //= 16
    hexnum = ""
    for i in reversed(remainders):
        if i >= 10:
            hexnum += alphabet[i - 10]
        else:
            hexnum += str(i)
    return hexnum


def overall():
    alphabet = ["A", "B", "C", "D", "E", "F"]
    print("1. Binary to Decimal")
    print("2. Binary to Hexadecimal")
    print("3. Decimal to Binary")
    print("4. Decimal to Hexadecimal")
    print("5. Hexadecimal to Binary")
    print("6. Hexadecimal to Decimal")
    print("7. Signed Binary to Decimal")
    print("8. Signed Decimal to Binary")

    choice = input("Choose an option (1–8): ")

    num = input("Enter the number: ")

    if choice == "1":
        print("Result:", bintodeccomplete(num))
    elif choice == "2":
        print("Result:", bintohex(num, alphabet))
    elif choice == "3":
        print("Result:", decpointtobin(num))
    elif choice == "4":
        print("Result:", dectohex(num, alphabet))
    elif choice == "5":
        print("Result:", hextobin(num, alphabet))
    elif choice == "6":
        print("Result:", hextodec(num))
    elif choice == "7":
        print("Result:", signedbintodec(num))
    elif choice == "8":
        print("Result:", signeddectobin(num))
    else:
        print("Invalid choice.")


final=overall()
print(final)








