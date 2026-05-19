#!/usr/bin/env python3

__counter = 0

def sum(list):
  global __counter
  __counter+=1
  the_sum=0
  for item in list:
    the_sum+=item
  return the_sum

def prodl(list):
  global __counter
  __counter+=1
  prod = 1
  for item in list:
    prod*=item
  return prod  


if __name__=="__main__":
  print("i prefere to be a module but I can do some tests for you!")
  my_list=[i+1 for i in range(5)]
  print(sum(my_list) == 15)
  print(prodl(my_list) == 120)

