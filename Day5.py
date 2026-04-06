# Reverse a List
#Q:Write a function to reverse the order of elememt in a list
#Logic:use list slicing or a loop to reverse the element
# mylist  =[40,55,76,88]
# mylist.reverse()
# print(mylist)


#check for palindrom List:
#Q:write a function to check if a list is a palindrom
#logic:compare the list its reverse
#WAp to check palindrom
# list = [1,2,3,2,1]
# print(list) #left to right
# print(list[::-1])#right to left

# if list ==list[::-1]:
#     print("Palindrom string")
# else:
#     print("Not palindrom string")


#Find common element in two lists:
#Q:write a function to find common elements between two lits:
#logic:use list comprehensions a loop to compare elements:
# def common(a, b):
#     res = []
#     for i in a:
#         if i in b and i not in res:
#             res.append(i)
#     return res

# print(common([1, 2, 3, 4], [3, 4, 5]))
#------------------------------------------------------------------------


#class is always in capital letters
#function call=calling function class operation=dot operator

# class Student:
#     roll_no =101
#     def studentData(self):
#         print("Student information")

# obj =Student()
# print(obj.roll_no)
# obj.studentData()


# class Demo:
#     def __init__(self):
#         print("I am constructor")
#     def msg(self):
#          print("Hello World!")
# obj1 = Demo()
# # print(obj1)
# obj2 =Demo()
# obj1.msg()


# class Hod:
#     def __init__(self):
#        self.name='devyani khavanekar'
#        self.age=21
#        self.empid=1001
#     def info(self):
#         print("My name is:",self.name)
#         print("My Age is:",self.age)
#         print("My emp id is:",self.empid)
# obj = Hod()
# obj.info()


# class Hod:
#     def __init__(self,name,age,rollno):
#         self.name = name
#         self.age =age
#         self.rollno =rollno

#     def show(self):
#         print('name=',self.name)
#         print('age=',self.age)
#         print('rollno=',self.rollno)

# obj = Hod('Arjun',45,101 ) 
# obj.show()    


#instance variable:
# class New:
#     def __init__(self):
#         self.a =10

# Obj1 =New()        
# Obj2 =New()  
# Obj3 =New() 
# print(Obj1.a) 
# print(Obj2.a) 
# print(Obj3.a) 
# Obj1.a =20
# print()
# print(Obj1.a) 
# print(Obj2.a) 
# print(Obj3.a) 


#declaring instance variable outside a claa by using ibject

# class Student:
#     def __init__(self):
#         self.s_name ="devyani"
#         self.s_rollno =101    #declaring a instance var inside a constructor

#     def getdata(self):
#         self.s_mb =2828282828  #declaring a instance var inside a instance method

# obj = Student()
# obj.getdata()
# del obj.s_mb      #delete the instance variable using obj
# obj.s_branch ="CE" #adding instance variable by using object
# print(obj.__dict__)   


#static variable
# class New:
#     a = 10   #static variale
#     def __init__(self):
#      self.name="devyani"  #Instance variable
    
# Obj1 =New()        
# Obj2 =New()  
# Obj3 =New() 
# print(Obj1.a) 
# print(Obj2.a) 
# print(Obj3.a) 
# New.a =50
# print(Obj1.a) 
# print(Obj2.a) 
# print(Obj3.a) 


#---------------------------------------------------------
#CURD Operation:
# import sys  

# class CRUD:
#     def __init__(self):
#         print("Student Managemant System")
#         self.studentID=[]
#         self.studentName=[]
#         self.studentRollNo=[]
#         self.studentCity=[]
      
#     def addStudent(self):
#         self.studentID.append(input("Enter studentID:"))  
#         self.studentRollNo.append(input("Enter student Roll No:")) 
#         self.studentName.append(input("Enter student Name:")) 
#         self.studentCity.append(input("Enter student City:")) 
#     def displayStudent(self):  
#         print("\nStudent Records:")
#         print("ID\tRollNo\tName\tCity") 
#         for i in range(len(self.studentID)):
#             print(("ID",self.studentID[i]) ,"\t"
#                   ("rollno",self.studentRollNo[i]),"\t"
#                   ("Name",self.studentName[i]),"\t"
#                   ( "city",self.studentCity[i]),"\t")
#             print("----------------------")   

# obj = CRUD()
# obj.addStudent()
# obj.displayStudent()



##Instance Method:
# class Student:
#     def __init__(self,name,rollno,mob):
#         self.name= name 
#         self.rollno= rollno
#         self.mob =mob

#     def display(self):
#         print(self.name,"",self.rollno,"",self.mob)

# stud = Student("Devyani",1001,6767676767) 
# stud.display()       


##Static method:
# class Student:

#     @staticmethod 
#     def get_personal_detail(firstname,lastname):
#         print("your personal detail=",firstname,lastname)

#     @staticmethod
#     def contact_detail(mob_no,rollno):
#         print("your contact detail=",mob_no,rollno)

# Student.get_personal_detail("devyani","khavanekar")
# Student.contact_detail(4545454545,1001)            

#-----------------------------------------------------------------------------------------------
#Inheritance
##Extending property from one class to another class is called ingeritance
#directly we are getting here reusability concept
#1.BAse claa:A class which inherits its prperty to another is called base class or parent class.
#2.Derived class:A class in which properties are inherited called as derived class or child class
# Types of inheritance:
# 1.single 
# 2.Multilevel
# 3.Multiple


#Single inheritnce
# class College:
#     def college_name(self):
#         print("Modern College")

# class Student(College):
#     def student_info(self):        
#         print("Name:Devyani" )
#         print("Branch: Computer")

# obj =Student()
# obj.college_name()
# obj.student_info()


##Multilevel inheritance
# class College:
#     def college_name(self):
#         print("Modern College")
# #===========================================
# class Student(College):
#     def student_info(self):
#         print("Name: devyani khavanekar")
#         print("Branch: Computer")
# #==============================================
# class Exam(Student):
#     def subject(self):
#         print("Subject1: Design Enfineering")
#         print("Subject2: Math")
#         print("Subject3: C-Language")

# obj = Exam()
# obj.college_name()
# obj.student_info()
# obj.subject()        
        

##Multiple inheritance:        
# class SubjMarks:
#     math=int(input("Enter paper marks of math:"))
#     DE=int(input("Enter paper marks of designe Engineering:"))
#     C=int(input("Enter paper marks of C language:"))
#     english=int(input("Enter paper marks of english:"))
# #=================================================================    
# class PractMarks:
#     cpract =int(input("Enter practicals marks of c language:")) 
# #=======================================================================      
# class Result(SubjMarks,PractMarks):
#     # print("if student pass in both=subject and p.ractical paper then pass")
#     def total(self):
#         if self.math>=40 and self.DE>=40 and self.C>=40 and self.english>=40 and self.cpract>=20:
#             print("pass")
#         else:
#             print("fail")
# obj=Result()
# obj.total() 


#Polymorphism:
# class Principal:
#     def role(self):
#         print("i am managing all activity of college")
# class Dean:
#     def role(self):
#         print('Dean= Iam decision taking person')

# class Hod:
#     def role(self):
#         print('Hod = I have responsibility of Teacher and Student')
# class Faculty:
#     def role(self):
#         print('Faculty = I have to complete syallabus successfully')
# #===================================================================
# def func(obj):
#     obj.role()
# campus=[Principal(),Dean(),Hod(),Faculty()]
# for obj in campus:
#     func(obj)        


#Puthon does't suuport method overloading and argument overloading

# class Arithmatic:
#     def add(self,a):
#         print(a)
#     def add(self,a,b,c):
#         print(a+b)   
#     def add(self,a,b,c):
#         print(a+b+c)   
# obj = Arithmatic()
# obj.add(10)
# obj.add(10,20)
# obj.add(1,2,3)     


#handel with dafault argument x
# class Arithmatic:
#     def add(self,a=None,b=None,c=None):
#         if a!=None and b!=None:
#             print(a+b)
#         elif a!=None and b!=None and c!=NOne:
#             print(a+b+c)
#         else:
#             print("enter atleast two argument")
# obj = Arithmatic()
# obj.add(10)
# obj.add(10,20)
# obj.add (1,2,3)


#Construictor
# class Arithmatic:
#     def __init__(self):
#         print("There is no arugument")
#     def __init__(self,a):
#         print("Passing one arugument")
#     def __init__(self,a,b):
#         print("Passing two arugument")

# obj =Arithmatic()
# obj = Arithmatic(10)
# obj = Arithmatic(2,2)


#overriding python support
#there are two tyoes i.e method or constructor overriding and python support both


#method overiding(parent and child relationship must be there)
# class Rbi:
#     def home_loan(self):
#         print("Home Loan =7.5")
#     def carLoan(self):
#         print("Car Loan 8%")

# class Sbi(Rbi):
#     def home_loan(self):
#         print("Sbi Provide home loan =6.5")
#         super().home_loan()
# obj = Sbi()
# obj.home_loan()
# obj.carLoan()



#using usper class method we can convert parent class method into child class but parent and child in raltionship
#obj=child()
#cvonstructor overiding

##Constructor overiding 
# class Father:
#     def __init__(self):
#         print("Father:= i am allready at breakfast table")
        
# class Child(Father): 
#     def __init__(self):
#         print("Child:= i will be late for breakfast") 
#         super().__init__()

# obj = Child()



