class Car:
    def __init__(self,color,size):
        self.color=color
        self.size=size
    def toyota(self,prize):
        return print(f'my toyota car color is {self.color} with size {self.size} and the prize is {prize}$')
    def roll_royue(self,prize):
        return print(f'my roll royue car color is {self.color} with size {self.size} and the prize is{prize}$')
    def jaguar(self,prize):
        return print(f'my jaguar car color is {self.color} with size {self.size} and the prize is{prize}$')
p=Car(color='black',size=50)
p.toyota(5000)    
p.jaguar(2000)    
p.roll_royue(10000)