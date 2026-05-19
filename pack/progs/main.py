#import pack.modules.module as module

# from pyclbr import Class
# from sys import path
# path.append("C:\\Users\\simat\\Projects\\Python\\pack")

#from modules import module
#from extra import iota

# import modules.module
# import extra.iota

# #import extra.good.best.sigma

# from extra.good.best import sigma as sig


# print(extra.iota.funI())

# zeroes = [0 for i in range(5)]
# ones = [1 for i in range(5)]
# print(modules.module.sum(zeroes))
# print(modules.module.prodl(ones))
# print(sig.funS())




# '''multyline'''  \n counts  ord() chr() string[0] for Slices in not in 
# fun: min() max() list()  
# met: index() count() capitalize() center(" ",*) endswith(" ") find() -1

# s='S'

# try:
#   sequenc="AsgoeoirgnioenognezFEOIFOIW"
#   print(ord("a"),ord("b"),ord('c'))
# except ValueError:
#   print("you can't devide by zero!")

# print(min("Aaz"),max("Asdffgz"))

# print(sequenc.index("z"))

# print('lambda30'.isalnum())
# print('lambda'.isalnum())


# class My_class:
#   def __init__(self):
#     self.name="sima"
#     self.__stack=[]

# persson=My_class()

# print(persson.name)

# try:
#   print(persson.__stack)
# except AttributeError:
#   print("tris is secret!")  


# class Stack:

#   __cnt=0
#   def __init__(self):
#     self.__stack=[]
#     Stack.__cnt+=1

#   def get_length(self):
#     val=len(self.__stack)
#     return val
  

      
#   def push(self,val):
#     self.__stack.append(val)

#   def pop(self):
#     val=self.__stack[-1]
#     del self.__stack[-1]
#     return val    
  
# stack=Stack()
# stack1=Stack()
# stack2=Stack()

# stack.push(3)
# stack.push(2)
# stack.push(1)

# print(stack.get_length())

# print(stack._Stack__stack)


# stack.__name = "Sima"


# print("******")

# print(stack2.__dict__)
# print(Stack.__dict__)




# print(stack.pop())
# print(stack.pop())
# print(stack.pop())

# print(stack.get_length())


# class Adding_stack(Stack):
#   def __init__(self):
#     Stack.__init__(self)
#     self.__sum=0

#   def get_sum(self):
#     return self.__sum  

#   def push(self,val):
#     Stack.push(self,val)
#     self.__sum+=val 

#   def pop(self):
#     val=Stack.pop(self)
#     self.__sum-=val
#     return val  



# class ExempleClass:
#   varia=1
#   def __init__(self,val):
#     ExempleClass.varia=val
#     self.variai=val

# print("****0")
# print(ExempleClass.__dict__)
# exemple_object = ExempleClass(5)

# print("****1")
# print(ExempleClass.__dict__)
# print("****2")
# print(exemple_object.__dict__)

# print("****3")

# print(hasattr(ExempleClass,"varia"))
# print(hasattr(exemple_object,"varia"))
# print(hasattr(ExempleClass,"variai"))
# print(hasattr(exemple_object,"variai"))
# def stringTime(hours,minutes,secods):
#   def timeSeg(seg): 
#     if seg < 10:
#       return "0"+str(seg)
#     else:
#       return str(seg)
#   return timeSeg(hours)+":"+timeSeg(minutes)+":"+timeSeg(secods)  



# class Timer:
#   def __init__(self,hours=0,minutes=0,secondes=0):
#     self.__h=hours
#     self.__m=minutes
#     self.__s=secondes
  
#   def __str__(self):
#     return stringTime(self.__h,self.__m,self.__s)

#   def previous_second(self):
#     self.__s-=1
#     if self.__s<0:
#       self.__s=59
#       self.__m-=1
#       if self.__m<0:
#         self.__m=59
#         self.__h-=1 
#         if self.__h<0:
#           self.__h=23
#     # print(stringTime(self.__h,self.__m,self.__s))       

#   def nex_second(self):
#     self.__s+=1
#     if self.__s>59:
#       self.__s=0
#       self.__m+=1
#       if self.__m>59:
#         self.__m=0
#         self.__h+=1 
#         if self.__h>23:
#           self.__h=0
#     # print(stringTime(self.__h,self.__m,self.__s))        

    
# timer = Timer(23, 59, 59)
# print(timer)
# timer.nex_second()
# print(timer)
# timer.previous_second()
# print(timer)



# class Level1:
#     variable_1 = 100
#     def __init__(self):
#         self.var_1 = 101

#     def fun_1(self):
#         return 102


# class Level2(Level1):
#     variable_2 = 200
#     def __init__(self):
#         super().__init__()
#         self.var_2 = 201
    
#     def fun_2(self):
#         return 202


# class Level3(Level2):
#     variable_3 = 300
#     def __init__(self):
#         super().__init__()
#         self.var_3 = 301

#     def fun_3(self):
#         return 302


# obj = Level3()

# print(obj.variable_1, obj.var_1, obj.fun_1())
# print(obj.variable_2, obj.var_2, obj.fun_2())
# print(obj.variable_3, obj.var_3, obj.fun_3())

# import time

# class Vehicle:
#     def change_direction(self,left,on):
#         pass

#     def turn(self,left):
#         self.change_direction(left,True)
#         time.sleep(0.25)
#         self.change_direction(left,False)



# class TrackedVehicle(Vehicle):
    
#     def control_track(self,left, stop):
#         pass
#     def change_direction(self,left,on):
#         self.control_track(left,on)

# class WheeledVehicle:
#     def turn_front_wheels(self,left, on):
#         pass
#     def change_direction(self,left,on):
#         self.turn_front_wheels(left,on)

# class Fib:
#     def __init__(self, nn):
#         print("__init__")
#         self.__n = nn
#         self.__i = 0
#         self.__p1 = self.__p2 = 1

#     def __iter__(self):
#         print("__iter__")
#         return self

#     def __next__(self):
#         print("__next__")		
#         self.__i += 1
#         if self.__i > self.__n:
#             raise StopIteration
#         if self.__i in [1, 2]:
#             return 1
#         ret = self.__p1 + self.__p2
#         self.__p1, self.__p2 = self.__p2, ret
#         return ret


# for i in Fib(10):
#     print(i)



# class Ranger:
#     def __init__(self,n):
#         self.__n=n
#         self.__i=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.__i>=self.__n:
#             raise StopIteration
#         ret=self.__i
#         self.__i+=1
#         return ret

# ranger=Ranger(5)
# for i in ranger:
#     print(i) 


# def pw2gnrt(n):          #generator
#     for i in range(n):
#         yield 2**i           


# for i in pw2gnrt(8):
#     print(i)

# print()
# print('$$$$$$$$')
# print()

# for i in range(20):
#     if i in pw2gnrt(4):
#         print(i)






# list=[1 if i % 2==0 else 0 for i in pw2gnrt(8)] #list
# generator=(1 if i % 2==0 else 0 for i in pw2gnrt(8)) # generator


# pow = lambda x,y:x**y

# from os import strerror

# try:
#     stream = open('C:\\Users\\simat\\Projects\\Python\\pack\\progs\\text.txt',mode="r+t")
#     # line=stream.readlines(60)

#     # print(line)
#     # counter=0
#     for line in stream.readlines():
#         print(line)
#     #     counter+=1
#     #     line=stream.readline(20)
#     stream.close()
#     print("text has:lines")

# except IOError as exc:
#     print("Cannot open the file:", strerror(exc.errno))


from os import strerror

# try:
#   ccount=0
#   stream=open('C:\\Users\\simat\\Projects\\Python\\pack\\progs\\text.txt',mode="r+t")
#   ch=stream.read(1)
#   while ch!='':
#     print(ch,end='')
#     ccount+=1
#     ch=stream.read(1)
#   stream.close()  
# except IOError as e:
#   print('file is faild due to: ',strerror(e.errno))

# print ('\n\nfile has ',ccount,' characters') 

try:
  stream=open('pack\\progs\\newtxt2.txt',mode='wt')
  for i in range(10):
   s='line# '+str(i+1)+'\n'
   stream.write(s)
  stream.close()  

except IOError as e:
  print('file is faild due to: ',strerror(e.errno))