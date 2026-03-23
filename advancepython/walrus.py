# Using walrus operator 

# if(n := len([1, 2, 3, 4, 5])) > 3:
#     print(f"List is too long ({n}) elements , expected <=3 ")


# try catch 

try:
    with open("text.file" , "r") as file:
        print(file.read)
except:
    print("no file is found")    


try:
    with open("text.file" , "r") as newfile:
        print(file.read)
except Exception as e:
    print(e)        


print("Thank you sir")