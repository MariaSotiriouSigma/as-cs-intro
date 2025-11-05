#split equation into small equations, right order, include spaces

def splitop(operation,symbols,numbers):
    operation=operation.replace(" ","")
    parts=[]
    i=0
    while i<(len(operation)):
        if operation[i] in numbers or operation[i]==".":
            num=""
            while i<len(operation) and(operation[i] in numbers or operation[i]=="."):
                num = num+operation[i]
                i+=1
            parts.append(num)
        elif operation[i:i+2]== "//" or operation[i:i+2]=="**":
            parts.append(operation[i:i+2])
            i+=2
        elif operation[i] in symbols:
            parts.append(operation[i])
            i+=1
    return parts


def sort_parts(parts):
    final=[]
    test=[]
    for part in parts:
        try:
            float(part)
            final.append(part)
        except ValueError:
            if part in order:
                while test and test[-1] in order and order[test[-1]]<=order[part]:
                    final.append(test.pop())
                test.append(part)
            elif part=="(":
                test.append(part)
            elif part==")":
                while test and test[-1]!="(":
                    final.append(test.pop())
                test.pop()

    while test:
        final.append(test.pop())

    return final

def calc(final,symbols):
    waiting=[]
    for part in final:
        if part not in symbols:
            waiting.append(float(part))
        else:
            lnum=waiting.pop()
            fnum=waiting.pop()
            if part=="**":
                waiting.append(fnum**lnum)
            elif part=="V":
                waiting.append(lnum**(1/fnum))
            elif part=="*":
                waiting.append(fnum*lnum)
            elif part=="//":
                waiting.append(fnum//lnum)
            elif part=="/":
                waiting.append(fnum/lnum)
            elif part=="%":
                waiting.append(fnum%lnum)
            elif part=="+":
                waiting.append(fnum+lnum)
            elif part=="-":
                waiting.append(fnum-lnum)
    return waiting[0]


operation=input("Enter a mathematical operation")
symbols=["%","*","-","//","V","+","**","(",")","/"]
numbers=["1","2","3","4","5","6","7","8","9","0"]
order={"V":1,"**":1,"*":2,"/":2,"//":2,"%":2,"+":3,"-":3}
parts=splitop(operation,symbols,numbers)
final=sort_parts(parts)
res=calc(final,symbols)
print(res)
