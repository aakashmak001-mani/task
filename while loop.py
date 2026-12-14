# def portal():
#     add_student="share link"
#     while add_student !="stop":
#         add_student=input("enter your Eid:")
#         print(add_student)
#     else:
#         print("got link")
#
# portal()

# number = [[1, 2, 3, 4, 5], [6, 7, 8, 9]]

# for i in range(0, len(number)):
#     for j in range(0,len(number)):
#         print(number[i],number[j])
#
#
# def free_check():
#    employee ="chennai,theni,coimbator,chennai"
#    employee = employee.split(",")
#    count={}
#    print(employee)
#    for i in employee:
#        if i in count:
#            count[i]+=1
#        else:
#            count[i]=1
#
#    print(count)
#
# free_check()

# class account:
#     def __init__(self,withdraw,deposit):
#         self.withdraw =withdraw
#         self.deposit =deposit
#     def withdraw(self):
#         print(f"{self.withdraw} check the account balance")
#         print(f"{self.deposit} deposit my account number")
#
# withdraw =input("enter your account2 number:")
# deposit =input("enter your amount :")
# account = account(withdraw, deposit)
# account.withdraw(10000)
# account.deposit()


class account:
    def __init__(self,acc_balance):
        self.balance =acc_balance
    def withdraw(self,amount):
        self.balance =self.balance -amount
    def deposit(self,amount):
        self.balance =self.balance + amount
    def check_balance(self):
        print(f"{self.balance} check the account balance")

acc=account(1000)
acc.check_balance()
acc.deposit(100)

class Employee:
    def __init__(self ):
        self.name=""
        self.email=""
        self.address=""
        self.salary=""
        self.age=""
class devloper(Employee):
    def __init__(self):
        super().__init__()
    def devloper(self):
        self.name=input("Enter your name")
        self.email=input("Enter your email")
        self.address=input("Enter your address")
        self.salary=input("Enter your salary")
        self.age=input("Enter your age")
        print(self.name,self.email,self.salary,self.age)



