location = str(__file__)
omit = True
directory = ""
for i in range(1, len(location)+1):
    iter = location[-i]
    if omit:
        if iter == "\\" or iter == "/":
            omit = False
        else:
            pass
    if not omit:
        directory = iter + directory
print(directory)
wait = input()
