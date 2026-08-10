# problem 1
class Person:
    def __init__(self,Name,Age):
        self.Name=Name
        self.Age=Age
    def display(self):
        print(f"Name of the Student: {self.Name}")
        print(f"Age of the Student: {self.Age}")
class Student(Person):
    def __init__(self, Name, Age,RollNo,Marks):
        super().__init__(Name, Age)
        self.RollNo=RollNo
        self.Marks=Marks
    def display1(self):
         self.display()
         print(f"Rollno of the Student: {self.RollNo}")
         print(f"Mark of the Student: {self.Marks}")

ObjStud=Student("Shan",21,11223,90)
ObjStud.display1()
print("=====================================================")
# problem 2
class Employee:
    def __init__(self,EmployeeId,EmployeeName):
        self.EmployeeId=EmployeeId
        self.EmployeeName=EmployeeName
    def dis(self):
        print(f"EmployeeId=    {self.EmployeeId}")
        print(f"Employee Name=  {self.EmployeeName}")
class Manager(Employee):
    def __init__(self, EmployeeId, EmployeeName,Dept):
        super().__init__(EmployeeId, EmployeeName)
        self.Dept=Dept
    def diss(self):
        self.dis()
        print(f"Employee Department=  {self.Dept}")
EmployeeId=int(input("Enter the EmployeeId"))
EmployeeName=input("Enter the Employee Name")
Dept=input("Enter the Department")
ObjEmpMan=Manager(EmployeeId,EmployeeName,Dept)
ObjEmpMan.diss()
print("===========================================")
# Problem 3
class Vechicle:
    def Start(self):
        print("Vechicle!!")
class Car(Vechicle):
    def drive(self):
         print("Carrrrrrr")
Cars=Car()
Cars.Start()
Cars.drive()
print("============================================")
#problem 4
class Account:
    def __init__(self,AccountNumber,Balance):
        self.AccountNumber=AccountNumber
        self.Balance=Balance
    def display(self):
        print("Account Details")
        print("Account Number",self.AccountNumber)
        print("Balance",self.Balance)
class SavingsAccount(Account):
    def __init__(self,AccountNumber,Balance,Interest):
        super().__init__(AccountNumber,Balance)
        self.Interest=Interest
    def Interestss(self):
        interest_amount=self.Interest*self.Balance/100
        print("Interest",interest_amount)
objSaving=SavingsAccount(123,900,2)
objSaving.Interestss()
print("===================================================")
#problem 5

class Member:
    def __init__(self,MemberId,MemberName):
        self.MemberId=MemberId
        self.MemberName=MemberName
    def MemberDetails(self):
        print("Member Detail")
        print("Member Id",self.MemberId)
        print("Member Name",self.MemberName)
class LibraryMember(Member):
    def __init__(self, MemberId, MemberName,BookIssued):
        super().__init__(MemberId, MemberName)
        self.BookIssued=BookIssued
    def MemberDetails2(self):
        super.MemberDetails()
        print("BooksIssed",self.BookIssued)
MemberId=int(input("Enter the Member Id"))
MemberName=input("Enter the MemberName")
BookIssued=int(input("Enter the BookIssued"))
objLib=LibraryMember(MemberId,MemberName,BookIssued)
objLib.MemberDetails()

       





        

    







    
        