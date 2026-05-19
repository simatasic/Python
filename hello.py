##largest=-9999999999
##num=int(input('insert number or -1 to exit: '))
##while num!=-1:
##    if num>largest:
##        largest=num
##    num=int(input('insert number or -1 to exit: '))
##print('largest number is: ',largest)

##odd=0
##even=0
##num=int(input('insert number or 0 to exit: '))
##while num!=0:
##    if num%2==0:
##        even+=1
##    if num%2==1:
##        odd+=1
##    num=int(input('insert number or 0 to exit: '))
##print('number of odds is: ',odd,'\nnumber of evens is: ',even)

##cont=5
##while cont>0:
##    print(cont)
##    cont-=1

##cont=5
##while cont:
##    print( cont,'inside the loop')
##    cont-=1
##print(cont,'outside the loop')


##magNum=6
##num=int(input('insert number: '))
##while num!=magNum:
##    print('ha, ha, ha')
##    num=int(input('insert number: '))
##print('wel done MF you are free!')

##for i in range(1,6):
##    print(i,' Mississippi\n')
##print('Ready or not here I come!')

##for i in range(1,6):
##    if i==3:
##        break
##    print('inside the loop ',i)
##print('outside the loop')

##for i in range(1,6):
##    if i==3:
##        continue
##    print('inside the loop ',i)
##print('outside the loop')

##pas='Chupacabra'
##word=str(input('insert word: '))
##while True:1
##    if word=='Chupacabra':
##        break
##    word=str(input('insert word: '))
##print('You\'ve successfully left the loop.')


##word=str(input('insert word: '))
##word=word.upper()
##wordNoVoWels=""
##for letter in word:
##    if letter == "A":
##        continue
##    if letter == "E":
##        continue
##    if letter == "I":
##        continue
##    if letter == "O":
##        continue
##    if letter == "U":
##        continue
##    else:
##        wordNoVoWels+=letter
##print(wordNoVoWels)

##nb=int(input('insert number of blocks: '))
##nl=1
##l=0
##while nb>=nl:
##    l+=1
##    nb-=nl
##    nl+=1
##print("layers complete: ",l)

##number=int(input('insert natural number: '))
##cont=0
##while number !=1:
##    cont+=1
##    if number%2==0:
##        number/=2
##        print(int(number))
##    else:
##        number=3*number+1
##        print(int(number))
##print('number of steps: ',cont)

##for i in range(1, 11):
##    if i%2==0:
##        continue
##    print(i)

##x = 1
##while x < 11:
##    if x%2==0:
##        x+=1
##        continue
##    else:
##        print(x)
##        x+=1
##word=""
##for ch in "john.smith@pythoninstitute.org":
##    if ch == "@":
##        break
##    else:
##        word+=ch
##print(word)
##word=''
##for digit in "0165031806510":
##    if digit == "0":
##        digit="x"
##        word+=digit
##    else:
##        word+=digit
##print(word)

##for digit in "0165031806510":
##    if digit == "0":
##        print("x", end="")
##        continue
##    print(digit, end="")

##var = 17
##var_right = var >> 1
##var_left = var << 2
##print(var, var_left, var_right)

##numbers=[10,5,7,2,1]
##print('Original list contents: ',numbers)
##
##numbers[0]=111
##print('List contents: ',numbers)
##
##numbers[1]=numbers[4]
##print('List contents: ',numbers,len(numbers))
##
##hat=[1,2,3,4,5]
##hat[2]=input('insert middle element: ')
##del hat[-1]
##print('list lenght is: ',len(hat),hat)

##beatles=[]
##beatles.append("John Lennon"),
##beatles.append("Paul McCartney")
##beatles.append("George Harrison")
##print(beatles)
##for member in ["Stu Sutcliffe","Pete Best"]:
##    q=input("add a new member off Beatles "+member+" y/n: ")
##    if q=="n":
##        continue
##    elif q=="y":
##        beatles.append(member)
##print(beatles)
##beatles.insert(0,"Ringo Starr")
##print(beatles)

##list=[8,10,6,2,4]
##list1=list[-3:-1]
##list[2]=0
##print(list1,' space ',list)

##my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
##new_list=[]
##for i in my_list:
##    if i not in new_list:
##        new_list.append(i)
##print("The list with unique elements only:")
##print(new_list)

##list=[1,2,3,4,5]
##list1=list
##print(list)
##print("---------")
##del list1
##if list:
##    print(list)


##temps=[[0.0 for h in range(24)]for d in range(31)]
##
##squares=[x**2 for x in range(10)]
##
##twos=[2**i for i in range(8)]
##
##odds=[x for x in squares if x%2!=0]

##table=[["" for i in range(4)]for j in range(4)]
##for k in range(4):
##    for l in range(4):
##        if (k+l)%2==0:
##            table[k][l]=":("
##        else:
##            table[k][l]=":)"
##print(table[0][3])

##table=[[["" for i in range(3)]for j in range(3)]for z in range(3)]
##for m in range(3):
##    if m == 0:
##        for k in range(3):
##            for l in range(3):
##                if (k+l)%2==0:
##                    table[k][l][m]=":("
##                else:
##                    table[k][l][m]=":)"
##    table[k][l][m]="X"
##print(table[0][0][0])
##print(table[2][2][0])

##nums = [0,1,2,3]
##vals = nums[-1:-2]
##
##print(len(nums))
##def message():
##    print('Hello world!!!')
##
##message()


# school_class = {}

# while True:
#     name = input("Enter the student's name: ")
#     if name == '':
#         break

#     score = int(input("Enter the student's score (0-10): "))
#     if score not in range(0, 11):
# 	    break
#     if name in school_class:
#         school_class[name] += (score,)
#     else:
#         school_class[name] = (score,)

# for name in sorted(school_class.keys()):
#     adding = 0
#     counter = 0
#     for score in school_class[name]:
#         adding += score
#         counter += 1
#     print(name, ":", adding / counter)


# my_list=[1,2,3]

# my_tuple=tuple(my_list)
# print(my_tuple)

# my_tuple_01=my_tuple+(9,8,7)
# print(my_tuple_01)
# print(my_tuple_01[4])

# my_dictionary={
#   'cvet':'flower',
#   'voda':'vater',
#   'zemlja':'soil',
# }

# print(my_dictionary['voda'])

# my_tuple=tuple(my_dictionary.keys())
# print(my_tuple)

# my_tuple1=my_tuple[:1]
# print(my_tuple1)


# phonebook={}

# phonebook["Sima"]=41768
# phonebook["Marina"]=12345
# phonebook["Manuela"]=98765

# phonebook.popitem()
# phonebook.update({"Manuela":98765})
# for item in phonebook:
#   if "12345" in phonebook:
#     print("Yes")
#   else:
#     print("No")


# colors = (("green", "#008000"), ("blue", "#0000FF"))
# colors_dictionary={}
# for item in colors:
#   colors_dictionary.update({item[0]:item[1]})
# print(colors_dictionary)

# item1=my_dictionary['voda']
# print(item1)
# item2=my_dictionary.get('voda')
# print(item2)


# print('"Greg's book."')


# x = 10

# if x == 10: # True
#     print("x == 10")

# if x <= 10: # True
#     print("x <= 10")

# if x > 10: # False
#     print("x > 10")

# elif x > 0: # True
#     print("x > 0")

# elif x > 1: # True
#     print("x > 1")

# else:
#     print("else will not be executed")

# from random import randrange
# board=[['1','2','3'],['4','x','6'],['7','8','9']]
# global a

# def display_board(board):
#   for i in range(3):
#     print("+-------"*3,end="+\n")
#     print("|       "*3+"|")
#     print("|  ",board[i][0],"  |"," ",board[i][1],"  |"," ",board[i][2],"  |")
#     print("|       "*3+"|")
#   print("+-------"*3,end="+\n")

# def make_list_of_free_fields(board):
#   free_fealds=[]
#   for i in range(3):
#     for j in range(3):
#       if board[i][j]=="x" or  board[i][j]=="o":
#         continue
#       else:
#         free_fealds.append(board[i][j])
#   return free_fealds

# winner = False

# def victory_for(board):
#   global a
#   if board[0][0]==board[0][1] and board[0][1]==board[0][2]:
#     winner=True
#     a=board[0][0]
#     return winner
#   elif board[1][0]==board[1][1] and board[1][1]==board[1][2]:
#     winner=True
#     a=board[1][0]
#     return winner
#   elif board[2][0]==board[2][1] and board[2][1]==board[2][2]:
#     winner=True
#     a=board[2][0]
#     return winner
#   elif board[0][0]==board[1][0]and board[1][0]==board[2][0]:
#     winner=True
#     a=board[0][0]
#     return winner
#   elif board[0][1]==board[1][1] and board[1][1]==board[2][1]:
#     winner=True
#     a=board[0][1]
#     return winner
#   elif board[0][2]==board[1][2] and board[1][2]==board[2][2]:
#     winner=True
#     a=board[0][2]
#     return winner
#   elif board[0][0]==board[1][1] and board[1][1]==board[2][2]:
#     winner=True
#     a=board[0][0]
#     return winner
#   elif board[0][2]==board[1][1] and board[1][1]==board[2][0]:
#     winner=True
#     a=board[0][2]
#     return winner
#   else:
#     return False

# def enter_move(board):
#   move=input("Enter your move: ")
#   if move in make_list_of_free_fields(board):
#     for i in range(3):
#       for j in range(3):
#         if board[i][j]==move:
#           board[i][j]="o"

# def draw_move(board):
#   list = make_list_of_free_fields(board)
#   move=str(randrange(1,10))
#   while move not in list:
#     move=str(randrange(1,10))
#   if move in make_list_of_free_fields(board):
#     for i in range(3):
#       for j in range(3):
#         if board[i][j]==move:
#           board[i][j]="x"

# def play_game():
#  while not winner:
#   display_board(board)
#   enter_move(board)
#   draw_move(board)
#   display_board(board)
#   if victory_for(board):
#     display_board(board)
#     print( a,' won!')
#     break
# play_game()


# var = 2
# print(var) # outputs: 2


# def return_var():
#     global var
#     var = 5
#     return var


# print(return_var()) # outputs: 5
# print(var)

# import math

# print(math.sin(math.pi/2))

# from math import sin,pi

# print(sin(pi/2))


# x=10
# # every if statemant is executed independentlly
# if x>5:
#   print("first if")
# if x>9:
#   print("second if")
# if x<50:
#   print("last if")

# print("********")
# # cascade
# if x<5:
#   print("first if")
# elif x>9:
#   print("second if")
# elif x<8:
#   print("second if")
# else:
#   print("else")


# secret_number = 777

# number = int(input("enter secret number: "))

# while number!=secret_number:
#   print('wrong answer try again!')
#   number = int(input())
# print("congrats!")


# word = input("inseri palavra  :")
# word= word.upper()
# newWord=""
# for letter in word:
#  if letter == "A" or letter=="E" or letter=="I" or letter=="O" or letter=="U":
#   continue
#  else:
#   newWord+=letter
# print(newWord)


# blocks = int(input("numero de blocos: "))
# height=0
# while blocks>height:
#     height+=1
#     blocks-=height

# print(height)

# var = 17
# var_right = var >> 1
# var_left = var << 2
# print(var, var_left, var_right)


# from ast import mod
# from operator import le


# numbers = [10, 5, 7, 2, 1]

# print(numbers)


# numbers.append(4)

# del numbers[-1]

# numbers.insert(4,0)
# del numbers[-1]

# numbers2=[]

# for i in range(5):
#   numbers2.insert(0,i)

# print(numbers2)


# total=0

# for i in range(len(numbers)):
#   total+=numbers[i]

# print(total)


# numbers2[0],numbers2[4]=numbers2[4],numbers2[0]

# print(numbers2)

# sorted=True

# while sorted:
#   sorted=False
#   for i in range(len(numbers)-1):
#     if numbers[i]>numbers[i+1]:
#       sorted=True
#       numbers[i],numbers[i+1]=numbers[i+1],numbers[i]

# print(numbers)

# numbers.sort()

# print(numbers)

# list comprenhention

# squares = [x**2 for x in range(10)]

# odds=[x for x in squares if x%2!=0]

# print(squares)
# print(odds)


# temps=[[0.0 for h in range(24)] for d in range(31)]


# def isLeapYear(y):
#   if y%4 != 0:   #nije deljivo sa 4
#      return False
#   elif y%100 != 0:
#      return True
#   elif y%400 != 0:
#     return False
#   else:
#      return True


# def days_in_month(year,month):

#    if (month == "february") and (isLeapYear(year)):
#       return 29
#    elif month in ["january","marth","may","july","august","october","december"]:
#       return 31
#    elif month in ["april","june","september","november"]:
#       return 30
#    else:
#       return 28


# test_data = [1900, 2000, 2016, 1987]
# test_results = [False, True, True, False]
# for i in range(len(test_data)):
#     yr = test_data[i]
#     print(yr,"-> ",end="")
#     result = isLeapYear(yr)
#     if result == test_results[i]:
#         print("OK")
#     else:
#         print("Failed")
# def is_prime(n):
#   for i in range(2,n):
#     if((n%i)==0):
#       return False
#     else:
#       return True

# for i in range(1, 20):
#     if is_prime(i + 1):
#         print(i + 1,\
#                end=" ")
# print()


# print(9%3==0)
# print(15%3==0)
# print(7%3==0)

# def fib(n):
#   if n < 1:
#       return None
#   if n < 3:
#       return 1

#   elem_1 = elem_2 = 1
#   the_sum = 0
#   for i in range(3, n + 1):
#       the_sum=elem_1 + elem_2
#       elem_1=elem_2
#       elem_2=the_sum

#   return the_sum


# for n in range(1, 10): # testing
#     print(n, "->", fib(n))

# my_tuple=(1,10,100,1000)
# for tup in my_tuple:
#   print(tup)


# print(my_tuple[0])
# print(my_tuple[-1])
# print(my_tuple[1:])
# print("********")

# my_tuple1=()

# my_tuple2 = 1,

# print(my_tuple2)


# my_dictionary={"cat":"maca","dog":"kuca","horse":"konj"}

# for key in my_dictionary.keys():
#   print(my_dictionary[key])

# for val in my_dictionary.values():
#   print(val)


# for k,v in my_dictionary.items():
#   print(k," -> ",v)

# colors=(("green","#008000"),("blue","#0000FF"))
# colors_list=[["green","#008000"],["blue","#0000FF"]]

# colors1={}

# for col in colors:
#   colors1[col[0]]=col[1]

# print(colors1)

# colors2=dict(colors_list)

# print(colors2)


# print("    *     "*2,)
# print("   * *    "*2)
# print("  *   *   "*2)
# print(" *     *  "*2)
# print("***   *** "*2)
# print("  *   *   "*2)
# print("  *   *   "*2)
# print("  *****   "*2)
# print()


# h=int(input("hours: "))
# m=int(input("minutes: "))
# d=int(input("duration: "))

# h_in_minutes=h*60

# total_minutes=h_in_minutes+m+d
# minutes=str(total_minutes%60)
# total_hours=total_minutes//60
# hours=str(total_hours%24)


# print(hours+":"+minutes)

# import math

# print(math.sin(math.pi/2))

# for name in dir(math):
#   print(name,end="\t")


# from random import randrange,choice,sample
# from platform import platform,machine,processor,system,version,python_implementation,python_version_tuple


# # for i in range(10):
# #   print(randrange(10),end=",")
# #   print(randrange(0,11),end=",")
# #   print(randrange(0,11,1),end="    ")

# print()
# lista=[1,2,3,4,5,6,7,8,9,0]
# print(choice(lista))
# print()
# print(sample(lista,5))

# print(platform())
# print(machine())
# print(processor())
# print(system())
# print(version())
# print(python_version_tuple())
# print(python_implementation())


# students=[
#   {"name":"Hermione","house":"Grifindor","patronus":"Otter"},
#   {"name":"Harry","house":"Grifindor","patronus":"Stag"},
#   {"name":"Ron","house":"Grifindor","patronus":"Jack Russell"},
#   {"name":"Draco","house":"Slitherin","patronus":None}
# ]

# for student in students:
#   print(student["name"], student["patronus"])


# def main():
#   print_column(3)
#   print_row(4)

# def print_column(height):
#   for _ in range(height):
#     print("#")

# def print_row(width):
#   print("?"*width)

# main()

# def main():
#    camel=input("camelCase: ")
#    snake=to_snake(camel)
#    print(f'snake_case: {snake}')

# def to_snake(camstring):
#    snake=""
#    for ch in camstring:
#       if ch.isupper():
#         ch="_"+ch.lower()
#         snake=snake+ch
#       else:
#           snake=snake+ch
#    return snake
# main()

# def main():
#   due=50

#   while due>0:
#     print("Amout Due: ",due)
#     insert=int(input("Insert coint: "))

#     if insert==25 and due>=25:
#       due-=insert
#     elif insert==10 and due>=10:
#       due-=insert
#     elif insert==5 and due>=5:
#       due-=insert

#   print("Change Owed: ",due)

# main()


# def main():
#     plate = input("Plate: ")
#     if is_valid(plate):
#         print("Valid")
#     else:
#         print("Invalid")


# def nomix(s):
#     tempa=""
#     tempn=""

#     temps=list(s)
#     for i in range(len(temps)):

#         if temps[i].isalpha():
#             tempa+=s[i]
#         else:
#             tempn+=s[i]

#     if tempn.startswith("0"):
#         return False
#     if s.startswith(tempa) and len(tempa)>1:
#         return True
#     else:
#         return False


# def is_valid(s):
#     eval=True

#     if 2<=len(s)<=6:
#         eval=True
#     else:
#         return False

#     if  s.isalnum():
#         eval=True
#     else:
#         return False

#     if eval and nomix(s):
#         return True
#     else:
#         return False


# main()


# class ExampleClass:
#     __counter = 0

#     def __init__(self, val=1):
#         self.__first = val
#         ExampleClass.__counter += 1


# example_object_1 = ExampleClass()
# print(example_object_1.__dict__, example_object_1._ExampleClass__counter)
# example_object_2 = ExampleClass(2)
# print(example_object_2.__dict__, example_object_1._ExampleClass__counter)
# example_object_3 = ExampleClass(4)
# print(example_object_3.__dict__, ExampleClass.__dict__["_ExampleClass__counter"])


# class Exemple_class:
#     def __init__(self, atr):
#         if atr % 2 != 0:
#             self.a = atr
#         else:
#             self.b = atr


# exemple_object = Exemple_class(2)

# if hasattr(exemple_object, "b"):
#     print("atribut B is ", exemple_object.b)
# else:
#     print("atribut A is ", exemple_object.a)


# class Exemple_class:
#     a = 1

#     def __init__(self):
#         self.b = 2


# class Classy:
#     def __init__(self, name):
#         self.name = name

#     def __str__(self):
#         return f"Hello, {self.name}!"

#     def method(self, a):
#         print(a)

#     def __hidden(self):
#         print("hidden")


# class Sub_Classy(Classy):
#     def __init__(self, name):
#         super().__init__(name)


# # exemple_object = Exemple_class()
# object_classy = Sub_Classy("Sima")
# print(object_classy)

# object_classy.obj_attrib = 1
# object_classy.method(5)
# object_classy.method(1)

# object_classy._Classy__hidden()

# print(Classy.__name__)
# print(type(object_classy).__name__)

# value = getattr(object_classy, "obj_attrib")
# print(object_classy.obj_attrib)
# setattr(object_classy, "obj_attrib", 2)
# print(object_classy.obj_attrib)

# print(hasattr(Exemple_class, "a"))
# print(hasattr(Exemple_class, "b"))
# print(hasattr(exemple_object, "a"))
# print(hasattr(exemple_object, "b"))


# class Classty:
#     def meth(self):
#         print("text")


# obj_class = Classty()
# obj_class.meth()


# class Supere:
#     def __init__(self):
#         self.supVar = 11


# class Sub(Super):
#     def __init__(self):
#         super().__init__()
#         self.subVar = 12


# class Level1:
#     variable1 = 100

#     def __init__(self):
#         self.var_1 = 101

#     def fun_1(self):
#         return 102


# class Level2(Level1):
#     variable2 = 200

#     def __init__(self):
#         super().__init__()
#         self.var_2 = 201

#     def fun_2(self):
#         return 202


# class Level3(Level2):
#     variable3 = 300

#     def __init__(self):
#         super().__init__()
#         self.var_3 = 301

#     def fun_3(self):
#         return 302


# obj = Level3()

# print(obj.variable1, obj.var_1, obj.fun_1())
# print(obj.variable2, obj.var_2, obj.fun_2())
# print(obj.variable3, obj.var_3, obj.fun_3())


# class One:
#     def do_it(self):
#         print("do it from one")

#     def doanything(self):
#         self.do_it()


# class Two(One):
#     def do_it(self):
#         print("do it from two")


# objOne = One()
# objTwo = Two()

# objOne.do_it()
# objTwo.do_it()
# objOne.doanything()
# objTwo.doanything()


# import time


# class Vehicle:
#     def change_direction(self,side,state):
#         pass
#     def turn(self,direction):
#         self.change_direction(direction,True)
#         time.sleep(.25)
#         self.change_direction(direction,False)

# class TrackedVehicle(Vehicle):

#     def control_track(self,side,state):
#         pass

#     def change_direction(self,side,state):
#         self.control_track(side,state)


# class WheeledVehicle(Vehicle):

#     def turn_front_wheels(self,side,state):
#         pass

#     def turn_wheeles(self,direction):
# import time

# class Tracks:
#     def change_direction(self, left, on):
#         print("tracks: ", left, on)


# class Wheels:
#     def change_direction(self, left, on):
#         print("wheels: ", left, on)


# class Vehicle:
#     def __init__(self, controller):
#         self.controller = controller

#     def turn(self, left):
#         self.controller.change_direction(left, True)
#         time.sleep(0.25)
#         self.controller.change_direction(left, False)


# wheeled = Vehicle(Wheels())
# tracked = Vehicle(Tracks())

# wheeled.turn(True)
# tracked.turn(False)


# class Fib:

#     def __init__(self, nn):
#         self.__n = nn
#         self.__i = 0
#         self.__p1 = self.__p2 = 1

#     def __iter__(self):
#         return self

#     def __next__(self):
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


# def power(n):
#     pw = 1
#     for i in range(n):
#         yield pw
#         pw *= 2


# # for v in power(8):
# #     print(v)

# t = [x for x in power(5)]
# print(t)


# class Student:
#     def __init__(self, name, house):
#         self.name = name
#         self.house = house

#     def __str__(self):
#         return f"{self._name} is from {self._house}"

#     @property
#     def house(self):
#         return self._house

#     @house.setter
#     def house(self, house):
#         print("setting...")
#         if house not in ["Griffindor", "Hufflepuf", "Slytherin", "Ravenclaw"]:
#             raise ValueError("Invalid house")
#         self._house = house

#     @property
#     def name(self):
#         return self._name

#     @name.setter
#     def name(self, name):
#         self._name = name


# def main():

#     student = get_student()

#     print(student)


# def get_student():
#     name = input("Name: ")
#     house = input("House: ")
#     return Student(name, house)


# if __name__ == "__main__":
#     main()


# class Boy:
#     def __init__(self, name):
#         self.name = name

#     def __str__(self):
#         return self._name

#     @property
#     def name(self):
#         return self._name

#     @name.setter
#     def name(self, name):
#         self._name = name


# def main():
#     boy = Boy("sima")
#     print(boy)


# if __name__ == "__main__":
#     main()


# import os


# def main():


#   folder = input("insert serch path: ")
#   name = input("insert folsed name: ")
#   find("./tree", "python")


# def find(path, dir):
#     os.chdir(path)
#     cdir = os.getcwd()
#     content_list = os.listdir(cdir)
#     for name in content_list:
#         if name == dir:
#             print(f"{cdir}\\{dir}")
#         cdir = f"{cdir}\\{name}"
#         find(cdir, dir)

# if __name__ == "__main__":
#     main()


# import os


# class DirectorySearcher:

#     def find(self, path, dir):
#         try:
#             os.chdir(path)
#         except OSError:
#             # Doesn't process a file that isn't a directory.
#             return

#         current_dir = os.getcwd()
#         for entry in os.listdir("."):
#             if entry == dir:
#                 print(os.getcwd() + "/" + dir)
#             self.find(current_dir + "/" + entry, dir)


# directory_searcher = DirectorySearcher()
# directory_searcher.find("./tree", "python")


# s1 = "Where are the snows of yesteryear?"
# s2 = s1.split()
# print(s2)
# s3 = sorted(s2)
# print(s3[1])


def main():
    number = input("insert number: ")
    if number and number.isdigit():
        numbers = [
            ["###", "# #", "# #", "# #", "###"],
            ["  #", "  #", "  #", "  #", "  #"],
            ["###", "  #", "###", "#  ", "###"],
            ["###", "  #", "###", "  #", "###"],
            ["# #", "# #", "###", "  #", "  #"],
            ["###", "#  ", "###", "  #", "###"],
            ["###", "#  ", "###", "# #", "###"],
            ["###", "  #", "  #", "  #", "  #"],
            ["###", "# #", "###", "# #", "###"],
            ["###", "# #", "###", "  #", "  #"],
        ]
        digits = []
        for digit in number:
            digits.append(numbers[int(digit)])

        lines = create_lines(digits)
        for line in lines:
            for seg in line:
                print(seg, end="  ")
            print()

    else:
        raise ValueError("Type a nuber")


def create_lines(digits):
    lines = []
    n = 0
    for _ in range(5):
        line = []
        for digit in digits:
            line.append(f"{digit[n]}")
        n += 1
        lines.append(line)
    return lines


if __name__ == "__main__":
    main()
