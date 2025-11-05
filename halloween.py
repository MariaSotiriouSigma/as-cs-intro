size=int(input("Enter the size of the rocket (must be odd and atleast 5): "))
while size%2==0 or size<5:
    print("Invalid Input, size must be odd")
    size=int(input("Enter the size of the rocket"))

start=1
lines=0
while start<=size:
    diff=(size-start)//2
    print(" "*diff+start*"*"+" "*diff)
    start=start+2
    lines=lines+1

extraspaces=size-4
morespaces=size-2
print("|o"+" "*extraspaces+"o|")
for i in range(lines):
    print("|"+" "*morespaces+"|")
print(" "+"^"*morespaces)


