##def list_sum(lst):
##    s=0
##    for i in lst:
##        s+=i
##    return s
##print(list_sum([1,2,3]))

##def strange_list_fun(n):
##    strange_list=[]
##    for i in range(0,n):
##        strange_list.append(i)
##    return strange_list
##print(strange_list_fun(5))
    

##    if year%4==0 and year%100!=0 and year%400==0:
##        return True
##    else:
##        return False

##def is_year_leap(year):    
##    if year%4!=0:
##        return False
##    elif year%100!=0:
##        return True
##    elif year%400!=0:
##        return False
##    else:
##        return True
##
##
##def days_in_month(year,month):
##    if month<1 or month>12 or year<0:
##        return None
##    if month in [1,3,5,7,8,10,12]:
##        return 31
##    elif is_year_leap(year) and month==2:
##        return 29
##    elif not(is_year_leap(year)) and month==2:
##        return 28
##    else:
##        return 30


##def day_of_year(day,month,year):
##    
##    days=0
##    if month == 1:
##        days=day
##    else:
##        for i in range(1,month):
##            days=days+days_in_month(year,i)
##           # print(days,"\n")
##        days=days+day    
##    return days   
##        
##        
##print(day_of_year(31,12,2000))        

##test_years = [1900, 2000, 2016, 1987]
##test_months = [2, 2, 1, 11]
##test_days = [1,10,1,1]
##test_results = [32, 41, 1, 305]
##for i in range(len(test_years)):
##    yr = test_years[i]
##    mo = test_months[i]
##    day = test_days[i]
##    print(day,mo,yr, "->", end="")
##    result = day_of_year(day, mo, yr)
##    print(result)
##    if result == test_results[i]:
##        print("OK")
##    else:
##        print("Failed")    
    
##test_data = [1900, 2000, 2016, 1987]
##test_results = [False, True, True, False]
##for i in range(len(test_data)):
##    yr = test_data[i]
##    print(yr,"->",end="")
##    result = is_year_leap(yr)
##    if result == test_results[i]:
##        print("OK")
##    else:
##        print("Failed")


# num = int(input('insert natural number > 1: '))

# def is_prime_number(arg):
#     for i in range(2,arg):
#         if arg%i==0:
#             return False
#     return True   

# if is_prime_number(num):
#     print("prime number!!!")
# else:
#     print("not prime number!!!")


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
    
#     # if  s[0].isalpha() and s[1].isalpha():
#     #     eval=True
#     if  2<=(len(s))<=6:
#         eval=True
#     if  s.isalnum():
#         eval=True
#     else:
#         eval=False

#     if eval and nomix(s):
#         return True
#     else:
#         return False


# main()

    
# def returntrue(t):
#   tlist=list(t)
#   if t[0] == "s":
#     ret=str(tlist)
#     return ret
#   else:
#     return False

# print(returntrue("sima"))  