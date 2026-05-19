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

#list comprenhention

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


from random import randrange,randint,sid

sid(2)

print(randrange(10))
print(randrange(0,11))
print(randrange(0,11,1))


print(randint(0,1))