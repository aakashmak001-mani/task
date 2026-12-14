class total_calculation:
    def __init__(self,s1,s2,s3,s4,s5):
        self.mark1=s1
        self.mark2=s2
        self.mark3=s3
        self.mark4=s4
        self.mark5=s5
    def subject1(self):
        print(self.mark1,self.mark2,self.mark3,self.mark4,self.mark5)


tcal=total_calculation(91,82,63,24,23)
tcal.subject1()



class ATM:
    def transaction(self):
        print("Welcome to ATM")

class UPI(ATM):
    def transaction(self):
        print("UPI Transaction")
class Card(ATM):
    def transaction(self):
        print("Card Transaction")

card=Card()
Card.transaction()

class shape:
    def area_calculation(self):
        print("Area Calculation")
class rectangle(shape):
    def area_calculation(self):
        l=10
        b=23
        print("Rectangle Calculation",l*b)

