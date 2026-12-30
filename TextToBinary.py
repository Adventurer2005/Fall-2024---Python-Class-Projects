import math
raw = input(">> ")
for i in raw:
    iter = ord(i)
    for j in range(15, -1, -1):
        if math.floor(iter/2**j):
            print("1",end="")
            iter-=2**j
        else:
            print("0",end="")
        j-=1
    print()
