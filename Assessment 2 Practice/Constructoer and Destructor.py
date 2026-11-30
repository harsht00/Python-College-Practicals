class Car:
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price
        print("Constructor called")

    def display(self):
        print("Car Brand: ",self.brand)
        print("Car Model: ",self.model)
        print("Car Price: ",self.price)

    def __del__(self):
        print("Car Object Destroyed.")

c1=Car("Toyota","Innova",2300000)
c2=Car("Suzuki","Swift",1000000)

print("Car 1 Details:")
c1.display()

print("Car 2 Details:")
c2.display()

print("\nDeleting C1")
del c1

    
    