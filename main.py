class Math:
    def __init__(self,number): 
        self.number=number
    def check_odd_even(self): 
        if self.number%2==0: 
            print(self.number, "is even")
        else: 
            print(self.number, 'is odd')

a=int(input("Enter a Number: "))
b=Math(a)
b.check_odd_even()
