class Programmer:
    companyName = "Microsot"
    def __init__(self , name , salary , pin):
        self.name = name 
        self.salary = salary
        self.pin = pin 



p = Programmer("Ajeet" , 12000 , 2242)
print(p.name , p.salary , p.pin , p.companyName) 