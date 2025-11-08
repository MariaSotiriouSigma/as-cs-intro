def toparity(msg):
    typepar=input("Enter if you want to use even or odd parity: E/O  ")
    count=0
    for i in msg:
        if i=="1":
            count=count+1
    if typepar=="E":
        if count%2==0:
            msg="0"+msg
        else:
            msg="1"+msg
    else:
        if count%2==0:
            msg="1"+msg
        else:
            msg="0"+msg

    return msg

def tomajority(msg):
    newmsg=""
    reps=input("Enter the number of repetitions you want for each digit: 3, 5, 7")
    if reps=="3" or reps=="5" or reps=="7":
        for i in msg:
            newmsg=newmsg+i*int(reps)
    else:
        print("Invalid Input")

    return newmsg

def tocheck(msg):
    procsum=0
    j=1
    for i in msg:
        singlesum=int(i)*j
        if singlesum>10:
            for digit in str(singlesum):
                newsum=0
                newsum=int(digit)+newsum
        else:
            newsum=singlesum

        procsum=newsum+procsum

        if j==1:
            j=3
        else:
            j=1

    modulus=procsum%10
    finalres=10-modulus

    return str(finalres)

def fromparity(msg,specificparity):
    ones=0
    for i in msg:
        if i=="1":
            ones=ones+1

    if specificparity=="odd":
        if ones%2==0:
            print("Incorrect")
        else:
            print("Correct")
    elif specificparity=="even":
        if ones % 2 == 0:
            print(" Message sent is Correct")
        else:
            print(" Message sent is Incorrect")
    else:
        print("Invalid Input")

def frommajority(msg,reps):
    parts=[]
    newmsg=""
    lenmsg=len(msg)//reps
    for i in range(lenmsg):
        parts.append(msg[0:3])
        msg=msg[3:]

    zeros=0
    for i in range(len(parts)):
        for j in (parts[i]):
            if j=="0":
                zeros=zeros+1
        if zeros>(reps//2) and zeros!=0:
            newmsg=newmsg+"0"
        else:
            newmsg=newmsg+"1"
        zeros=0

    return newmsg

def fromcheck(msg,checkdigit):
    newcheck=tocheck(msg)
    if newcheck==checkdigit:
        print("Message sent is Correct")
    else:
        print("Message sent is Incorrect")





def completemenu():
    person=input("Are you the sender or the receiver? S/R")
    if person=="S":
        print("1:partiy bit")
        print("2: majority voting")
        print("3: check digit")
        choice=input("Which method do you want to use?")
        msg=input("Enter the message to be send")

        if choice=="1":
            final=toparity(msg)
            print("newmsg",final)

        elif choice=="2":
            final=tomajority(msg)
            print("newmsg",final)
        elif choice=="3":
            final= tocheck(msg)
            print(" the check digit is: ", final)
        else:
            print("Invalid Input")

    elif person=="R":
        print("1: parity bit")
        print("2: majority voting")
        print("3:check digit")
        choice=input("Which method has been used?")
        msg=input("Enter the message that was received: ")

        if choice == "1":
            specificparity=input("Enter whether odd or even parity was used (odd/even): ")
            fromparity(msg,specificparity)
        elif choice== "2":
            reps=int(input("Enter the number of repetitions for each digit"))
            final=frommajority(msg,reps)
            print("newmsg",final)
        elif choice== "3":
            checkdigit=input("Enter the checkdigit")
            fromcheck(msg,checkdigit)
        else:
            print("Invalid Input")

completemenu()