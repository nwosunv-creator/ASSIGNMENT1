#input 2 numbers
c = float(input("enter the value of c:"))
d = float(input("enter the value of d:"))

#if c is greater than d
if c>=d:
    difference = c-d
    print (f"{c}-{d} = difference")
    
#if d is greater than c
else:
    difference=d-c
    print(f"{d}-{c}= difference")