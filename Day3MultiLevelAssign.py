class Person:
    def __init__(self,Name,Age):
        self.Name=Name
        self.Age=Age
    def Display(self):
        print("Name of the Student",self.Name)
        print("Age of the Student",self.Age)

class Student(Person):
    def __init__(self, Name, Age,RollNumber,Marks):
        super().__init__(Name, Age)
        self.RollNumber=RollNumber
        self.Marks=Marks
    def Display2(self):
        super().Display()
        print("Roll No of the Student",self.RollNumber)
        print("MArks of the Student",self.Marks)
class Result(Student):
    def __init__(self, Name, Age, RollNumber, Marks):
        super().__init__(Name, Age, RollNumber, Marks)
    def wholedetails(Student):
        super().Display2()
objStudenDetail=Result("shan",21,2345,90)
objStudenDetail.wholedetails()
print("==================================================")
# problem 2
class Animal:
        def Eat(self):
            print("Animals are loveable creature")
class Dog(Animal):

        def Bark(self):
             print("Human's Best Friend")
class Play(Dog):
        def Ppupplay(self):
             print("Puppy loves to play")
objforAnimal=Play()
objforAnimal.Bark()
objforAnimal.Ppupplay()
objforAnimal.Eat
print("======================================================")

#problem3
class Company:
     def __init__(self,CompanyName):
          self.CompanyName=CompanyName
     def display(self):
           print("Company Name",self.CompanyName)
class Employee(Company):
    def __init__(self, CompanyName,EmployeeId,EmployeeName):
          super().__init__(CompanyName)
          self.EmployeeId=EmployeeId
          self.EmployeeName=EmployeeName
    def displaye(self):
          super().display()
          print("EmployeeId:  ",self.EmployeeId)
          print("EmployeeName: ",self.EmployeeName)
class Salarye(Employee):
    def __init__(self, CompanyName, EmployeeId, EmployeeName,Salary):
          super().__init__(CompanyName, EmployeeId, EmployeeName)
          self.Salary=Salary
    def SalaryDetail(self):
         super().displaye()
         print("The Salary is ",self.Salary)
CompanyName=input("Enter the Company Name")
EmployeeId=input("Enter the Employee Id")
EmployeeName=input("Enter the Employee Name")
Salary=int(input("Enter the Salary"))
ObjComp=Salarye(CompanyName,EmployeeId,EmployeeName,Salary)
ObjComp.SalaryDetail()
     
           
          
          


        