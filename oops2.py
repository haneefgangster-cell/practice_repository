class dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def bark(self):
        print(f"{self.name} says:woofs!!")

my_dog=dog("sanjay",36)
my_dog=dog("dheergayu",40)

print(my_dog.name)
print(my_dog.age)

my_dog.age=4
print(my_dog.age)

        
    
