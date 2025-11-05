def convert(longfile):
    compressed=""
    count=1
    for i in range(len(longfile)):
        if i=="\n":
            compressed=compressed+"\n"
        elif i!=(len(longfile)-1):
            if longfile[i]==longfile[i+1]:
                count=count+1
            else:
                if count<10:
                    count="0"+str(count)
                else:
                    count=str(count)
                compressed=compressed+count+longfile[i]
                count=1
        else:
            if count==1:
                count="0"+str(count)
                compressed=compressed+count+longfile[i]
            else:
                if count < 10:
                    count = "0" + str(count)
                else:
                    count = str(count)
                compressed = compressed + count + longfile[i]

    return compressed

def decompress(text):
    decompressed=""
    groups=[]
    reps=0
    group=""
    for i in text:
        group=group+i
        reps=reps+1
        if reps==3:
            groups.append(group)
            group = ""
            reps=0
            text=text[3:]

    for j in range(len(groups)):
        if groups[j][0]=="0":
            decompressed=decompressed+groups[j][2:]*int(groups[j][1:2])
        else:
            decompressed=decompressed+groups[j][2:]*int(groups[j][:2])

    return decompressed

def readfile(filename):
    with open(filename,"r") as file:
        content=file.read()
    return content


decision=input("Enter if you want to compress or decompress: d/c")
file=input("Enter if you want to use text or textfile: t/tf")


if decision=="d":
    texttodecompress = input("Enter the text to be decompressed")
    textactual = decompress(texttodecompress)
    print(textactual)
elif decision=="c" and file=="t":
    texttocompress = input("Enter the text to be compressed")
    result = convert(texttocompress)
    print(result)
elif decision=="c" and file=="tf":
    filename=input("Enter the text file name")
    content=readfile(filename)
    compressfile = convert(content)
    print(compressfile)
else:
    print("Invalid input")
