def findop(operation,symbols):
    for symbol in symbols:
        op=operation.find(symbol)
        if op!=-1:
            return op,symbol
    return None,None

def findnums(symbol,op,operation):
    if operation[op-1:op]==" ":
        bop=op-1
    else:
        bop=op
    if operation[op+1:op+2]==" ":
        length=len(symbol)+1
    else:
        length=len(symbol)
    fnum = float(operation[0:bop])
    lnum = float(operation[op + length:])
    return fnum,lnum

def turnop(op,operation,fnum,lnum):
    if operation[op:op+1]=="%":
        calc=fnum%lnum
        return calc
    elif operation[op:op+1]=="*":
        calc=fnum*lnum
        return calc
    elif operation[op:op+1]=="-":
        calc=fnum-lnum
        return calc
    elif operation[op:op+2]=="//":
        calc=fnum//lnum
        return calc
    elif operation[op:op+1]=="V":
        calc=lnum**(1/fnum)
        return calc
    elif operation[op:op+1]=="+":
        calc=fnum+lnum
        return calc
    elif operation[op:op+2]=="**":
        calc=fnum**lnum
        return calc

operation=input("Enter a mathematical operation")
symbols=["%","*","-","//","V","+","**","(",")"]

op,symbol=findop(operation,symbols)
fnum,lnum=findnums(symbol,op,operation)
res=turnop(op,operation,fnum,lnum)
print(res)

