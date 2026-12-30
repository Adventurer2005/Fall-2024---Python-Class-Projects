message = "使用繁體中文和合本的編碼。"
with open("file.txt", "w", encoding="utf-8") as outfile:
    outfile.write(message)