#Problem 1
#Parent Class 1
class Printer:
    def PrintDocument(self):
        print("Document Printed Successfulyy")
#Parent Class 2
class Scanner:
    def ScanDocument(self):
        print("Document Scanned Successfully")

#Child Class 
class OfficeMachine(Printer,Scanner):
    pass
objOffice=OfficeMachine()

#Call methods
objOffice.PrintDocument()
objOffice.ScanDocument()
print("======================================")
# Problem 2

class OnlinePayment:
    def OnlinePay(self):
        print("Payment made through Online Payment.")

class CashPayment:
    def CashPay(self):
        print("Payment made through Cash Payment.")

class Billing(OnlinePayment, CashPayment):
    pass

print("Problem 2: Online Payment Application")
objBill = Billing()
objBill.OnlinePay()
objBill.CashPay()


print("===========================")
# Problem 3:

class Calling:
    def MakeCall(self):
        print("Calling feature is available.")

class Camera:
    def TakePhoto(self):
        print("Photo captured successfully.")

class SmartPhone(Calling, Camera):
    pass

print("\nProblem 3: Smart Phone Features")
objPhone = SmartPhone()
objPhone.MakeCall()
objPhone.TakePhoto()


# ===========================
# Problem 4:

class PersonalInfo:
    def PersonalDetails(self):
        print("Name: Shan")
        print("Age: 21")

class ProfessionalInfo:
    def JobDetails(self):
        print("Department: IT")
        print("Salary: 50000")

class Employee(PersonalInfo, ProfessionalInfo):
    pass

print("\nProblem 4: Employee Information System")
objEmp = Employee()
objEmp.PersonalDetails()
objEmp.JobDetails()


# ===========================
# Problem 5

class Logging:
    def LogMessage(self):
        print("Log recorded successfully.")

class Database:
    def ConnectDatabase(self):
        print("Database connected successfully.")

class Application(Logging, Database):
    pass

print("\nProblem 5: Logging and Database Management")
objApp = Application()
objApp.LogMessage()
objApp.ConnectDatabase()


# ===========================
# Problem 6

class AcademicDetails:
    def Academic(self):
        print("Course: B.E CSE")
        print("CGPA: 8.5")

class PersonalDetails:
    def Personal(self):
        print("Name: Shan")
        print("Age: 21")

class StudentProfile(AcademicDetails, PersonalDetails):
    pass

print("\nProblem 6: Educational Portal")
objStudent = StudentProfile()
objStudent.Personal()
objStudent.Academic()


# ===========================
# Problem 7

class Engine:
    def EngineInfo(self):
        print("Engine: 1500 CC")

class Safety:
    def SafetyInfo(self):
        print("Airbags and ABS available")

class Car(Engine, Safety):
    pass

print("\nProblem 7: Vehicle Management System")
objCar = Car()
objCar.EngineInfo()
objCar.SafetyInfo()
    