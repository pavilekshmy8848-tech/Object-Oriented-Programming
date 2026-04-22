# class student:
#     s_name='Arjun'
# s1=student()
# s1.r_no=56
# s2=student()
# s2.r_no=79
# print('student name',s1.s_name)
# print('student r_no:',s1.r_no)
# print('student name:',s1.s_name)
# print('student r_no:',s2.r_no)

# class car:
#     B_name='BMW'
#     A_name='AUDI'
# s1=car()
# s1_price='10 lakhs'
# s1_colour='black'
# s2=car()
# s2_price='15 lakhs'
# s2_colour='red'
# print('car name',s1.B_name)
# print('price',s1_price)
# print('colour',s1_colour)
# print('car name',s2.A_name)
# print('price',s2_price)
# print('colour',s2_colour)

# class product:
#     def __init__(self,name,price):
#         self.name=name
#         self.price=price
#     def display(self):
#         print(self.name)
#         print(self.price)
# p1=product('computer',20000)
# p2=product('table',2000)
# p1.display()
# p2.display()


# class Bankaccount:
#     def __init__(self):
#           self.balance=0       
#           print('welcome to the machine')
#     def deposit(self):
#          amount=float(input('enter amount to be deposited'))
#          self.balance+=amount
#          print('amount deposited:',amount)
#     def withdraw(self):
#         amount=float(input('enter amount to be withdrawn'))
#         if self.balance>=amount:
#             self.balance-=amount
#             print('you withdrew:',amount)
#         else:
#             print('insufficient balance')
#     def display(self):
#         print('netavailable balance=',self.balance)

# s=Bankaccount()
# s.deposit()
# s.withdraw()
# s.display()

# class calculator:
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def add(self):
#         x=self.a+self.b
#         print('addition',x)
#     def sub(self):
#         y=self.a-self.b
#         print('substraction',y)
# s1=calculator(10,20)
# s1.add()
# s1.sub()

# class product:
#     count=1
#     def display(self):
#         print(product.count)
# p1=product()
# p1.display()

# class product:
#     count=1
#     def __init__(s,name,price):
#         s.name=name 
#         s.price=price
#         s.count=product.count
#         product.count+=1
#     def display(s):
#         print(s.name)
#         print(s.price)
#         print(s.count)
#     def __del__(self):
#          print('product destroyed')
# p1=product('computer',20000)
# p2=product('table',200)
# p1.display()
# p2.display()
# print('deleting p1')
# del p1
# print('deleting p2')
# del p2
        
# class bird:
#     wing=2
#     @classmethod
#     def fly(cls,name):
#         print('{}flies with {}wings'.format(name,cls.wing))
# bird.fly('sparrow')
# bird.fly('pigeon')

# class myclass:
#     n=0
#     def __init__(self):
#         myclass.n=myclass.n+1
#     @staticmethod
#     def noof_objects():
#             print('no of instances created:',myclass.n)
# obj1=myclass()
# obj2=myclass()        
# obj3=myclass()
# obj4=myclass()
# myclass.noof_objects()

# class student:
#     student_count=0
#     def __init__(self,rollno,name,course):
#         self.rollno=rollno
#         self.name=name
#         self.course=course
#         student.student_count+=1
#     def displaycount(self):
#         print("total students=",student.student_count)
#     def displaystudent(self):        
#         print('rollno:',self.rollno)
#         print('name:',self.name)
#         print('course:',self.course)
# st1=student(1,'arjun','ec')
# st2=student(2,'vivek',"EE")
# st1.displaystudent()
# st2.displaystudent()
# st2.displaycount()    

# class student:
#     def __init__(self,rollno,name,cou):
#         self.rollno=rollno
#         self.name=name
#         self.cou=cou
#     def display(self):
#         print('rollno:',self.rollno)
#         print('name;',self.name)
#         print('course:',self.cou)
# st1=student(1,"Arjun","EC")
# st1.display()
# at=getattr(st1,'name')
# print('get attr(st1,"name")',at)
# print('has attr(st1,"age")',hasattr(st1,'age'))
# print('set attr(st1,"age",21):')
# setattr(st1,"age",21)
# st1.display()
# print('age:',st1.age)
# st1.weight=62
# print('weight:',st1.weight)
# print('delete attribute weight')
# delattr(st1,'weight')
# print(st1.weight)

# class student:
#     'common base class for all students'
#     def __init__(self,rollno,name,course):
#         self.rollno=rollno
#         self.name=name
#         self.course=course
#     def displaystudent(self):
#         print('rollno',self.rollno)
#         print('name:',self.name)
#         print('course:',self.course)
# st1=student(1,'arjun','comp')
# st1.displaystudent()
# print(student.__doc__)
# print(student.__name__)
# print(student.__module__)
# print(student.__bases__)
# print(student.__dict_)

# class test:
#     def __init__(self):
#         self.__priv ='private member'
#         self._prot="protected member"
#         self.pub="public member"
#     def display(self):
#         print('inside class')
#         print(self.__priv)
#         print(self._prot)
#         print(self.pub)
# t=test()
# t.display()
# print('outside class')
# print(t.pub)
# print(t._prot)
# print(t.__priv)