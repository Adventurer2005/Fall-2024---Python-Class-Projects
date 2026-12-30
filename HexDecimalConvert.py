import math
command = True
while command:
    command = int(input("\n[0] Quit\n[1] Decimal\n[2] Hex\nInput: "))
    if command == 1:
        raw = 0
        while not raw:
            try:
                raw = int(input("\nNumber: "))
            except:
                print("Input was NOT a decimal integer.")
        hex = ""
        power = 0
        while 16**(power+1) <= raw:
            power+=1
        while power >= 0:
            digit = math.floor(raw/16**power)
            if digit < 10:
                hex+=chr(digit+48)
            elif digit >= 10:
                hex+=chr(digit+55)
            raw = raw%16**power
            power-=1
        print("Hex:", hex)

    if command == 2:
        raw = input("\nHex: ")
        power = len(raw)-1
        decimal = 0
        for i in raw.upper():
            if ord(i) >= 48 and ord(i) <= 57:
                decimal += (ord(i)-48)*(16**power)
            elif ord(i) >= 65 and ord(i) <= 70:
                decimal += (ord(i)-55)*(16**power)
            else:
                print("Input was NOT a hex.")
                break
            power -= 1
        print("Decimal:", decimal)
