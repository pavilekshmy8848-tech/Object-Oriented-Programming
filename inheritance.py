# class parent:
#     v1="value1"
#     v2="value2"
# class child(parent):
#     pass
# p=parent()
# print('using parent obj')
# print(p.v1,p.v2)
# c=child()
# print('using child object')
# print(c.v1,c.v2)

# class father:
#     def __init__(self):
#         self.property=80000
#     def display(self):
#         print('father property=',self.property)
# class son (father):
#     pass
# s=son()
# s.display()

# class student:
#     def getno(self,no):
#         self.no=no
#     def putno(self):
#         print('r_no',self.no)
# class test(student):
#     def getmarks(self,sub1,sub2):
#         self.sub1=sub1
#         self.sub2=sub2
#     def putmarks(self):
#         print('sub1 marks:',self.sub1)
#         print('sub2 marks:',self.sub2)
# class result(test):
#     total=0
#     def display(self):
#         result.total=self.sub1+self.sub2
#         self.putno()
#         self.putmarks()
#         print('total marks:',result.total)
# r=result()
# r.getno(2)
# r.getmarks(60,50)
# r.display()           

# class animal:
#     def __init__(self,name):
#         self.name=name
#     def eat(self):
#         print(self.name,'is eating')
#     def bark(self):
#         print(self.name,'is barking')
# class dog(animal):
#     pass
# d=dog('rocky')
# d.eat()
# d.bark()

# class animal:
#     def breath(self):
#         print('animal is breathing')
# class mammal(animal):
#     def walk(self):
#         print('mammal is walking')
# class dog(mammal):
#     def bark(self):
#         print('dog is barking')
# d=dog()
# d.breath()
# d.walk()
# d.bark()

# class bank:
#     def __init__(self,name,pin):
#        self.name=name
#        self.pin=pin
#     def verify_pin(self,entered_pin):
#         return self.pin==entered_pin
# class account(bank):
#     def __init__(self, name, pin,balance):
#         super().__init__(name, pin)
#         self.balance=balance
#     def check_balance(self):
#         print('current balance:',self.balance)
#     def deposit (self,amount):
#         if amount>0:
#             self.balance+=amount
#             print(amount,'deposited successfully')
#         else:
#             print('invalid deposit amount')
# class ATM(account):
#     def withdraw(self,amount):
#         if amount<=0:
#             print('invalid amount')
#         elif amount>self.balance:
#             print('insufficient balance')
#         else:
#             self.balance-=amount
#             print(amount,'withdrawn successfully')
#     def menu(self):
#         while True:
#             print('\n 1.check balance 2.deposit 3.withdraw 4.exit')
#             ch=int(input('enter choice'))
#             if ch==1:
#                 self.check_balance()
#             elif ch==2:
#                 amt=int(input('enter deposit amount:'))
#                 self.deposit(amt)
#             elif ch==3:
#                 amt=int(input('enter withdraw amount:'))
#                 self.withdraw(amt)
#             elif ch==4:
#                 print('thankyou for using atm')
#                 break
#             else:
#                 print('invalid choice')
# user=ATM('ROCKY',1234,1000)
# p=int(input('enterpin:'))
# if user.verify_pin(p):
#     user.menu()
# else:
#     print('wrong pin')

# class father:
#     def height(self):
#         print('height:6')
# class mother:
#     def nature(self):
#         print('nature:kind')
# class child(father,mother):
#     pass
# c=child()
# c.height()
# c.nature()

# class father:
#     def skill1(self):
#         print('father:gardening skills')
# class mother:
#     def skill2(self):
#         print('mother:cooking skills')
# class child(father,mother):
#     def skill3(self):
#         print('child:coding skill')
# c=child()
# c.skill1()
# c.skill2()
# c.skill3()

# class father:
#     def __init__(self,p2=0):
#         self.p2=p2
#     def display(self):
#         print('fathers property=',self.p2)
# class son(father):
#     def __init__(self, p2=0,p1=0):
#         super().__init__(p2)
#         self.p1=p1
#     def display(self):
#         super().display()
#         print('childs property',self.p1)
# s=son(80000,20000)
# s.display()
        
# class animal:
#     def __init__(self,name):
#         self.name=name
#     def info(self):
#         print('animal name is:',self.name)
# class dog(animal):
#     def __init__(self, name,breed):
#         super().__init__(name)
#         self.breed=breed
#     def details(self):
#         print(self.name,'is a',self.breed)
# d=dog('buddy','golden retreiver')
# d.info()
# d.details()
        
# class person:
#     def __init__(self,name):
#         self.name=name
# class job:
#     def __init__(self,salary):
#         self.salary=salary
# class employee(person,job):
#     def __init__(self, name,salary):
#         person.__init__(self,name)
#         job.__init__(self,salary)
#     def details(self):
#         print(self.name,'earns',self.salary)
# emp=employee('jennifer',50000)
# emp.details()

# class person:
#     def __init__(self,name):
#         self.name=name
# class employee(person):
#     def show_role(self):
#         print(self.name,'is an employee')
# class manager(employee):
#     def department(self,dept):
#         print(self.name,'manages',dept,'department')
# mgr=manager('joy')
# mgr.show_role()
# mgr.department('HR')

# class person:
#     def __init__(self,name):
#         self.name=name
# class employee(person):
#     def role (self):
#         print(self.name,'works as an employee')
# class intern(person):
#     def role(self):
#         print(self.name,'is an intern')
# emp=employee('david')
# emp.role()
# intern=intern('eva')
# intern.role()

# class person:
#     def __init__(self,name):
#         self.name=name
# class employee(person):
#     def role(self):
#         print(self.name,'is an employee')
# class project:
#     def __init__(self,project_name):
#         self.project_name=project_name
# class teamlead(employee,project):
#     def __init__(self,name,project_name):
#         employee.__init__(self,name)
#         project.__init__(self,project_name)
#     def details(self):
#         print(self.name,'leads project:',self.project_name)
# lead=teamlead('sophia','ai developments')
# lead.role()
# lead.details()

# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# class student(person):
#     def __init__(self, name, age,rollno,marks):
#         super().__init__(name, age)
#         self.rollno=rollno
#         self.marks=marks
#     def display(self):
#         print('name:',self.name)
#         print('age:',self.age)
#         print('rollno:',self.rollno)
#         print('marks=',self.marks)
# class teacher(person):
#     def __init__(self, name, age,subject,salary):
#         super().__init__(name, age)
#         self.subject=subject
#         self.salary=salary
#     def details(self):
#         print('Mrs',self.name,'is teaching',self.subject,'and has salary',self.salary)
# s=student('Rohit','18','35','49')
# s.display()
# t=teacher('lekshmy','45','maths','50k')
# t.details()