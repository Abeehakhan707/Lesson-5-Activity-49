class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("name:",self.name)
        print("age:",self.age)

class employee(person):
    def __init__(self,name,age,id):
        super().__init__(name,age)
        self.id=id
    def display(self):    #overriding
        super().display()
        print("id:",self.id) 

a= employee("ram",20,101)
a.display()                   