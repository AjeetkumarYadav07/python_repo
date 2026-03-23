
# poemfl = open("poem.txt" , "r")
# data = poemfl.read()
# if("twinkle" in data):
#     print("twinkle is present in content")
# else:
#     print("no")    
# poemfl.close()


word = "Donkey"

with open("poem.txt", "r") as f:
    content = f.read()
    print(content)

content = content.replace(word, "###")

with open("file.txt", "w") as fi:
    fi.write(content)
