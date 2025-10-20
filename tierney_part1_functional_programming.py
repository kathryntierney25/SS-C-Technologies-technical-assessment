#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct 20 13:06:01 2025

@author: kathryntierney
"""

def remove_duplicates(lst):  
    unique_list=[]
    for x in lst:
        if x not in unique_list:
            unique_list.append(x)
    return unique_list


#test cases

print(remove_duplicates([1, 2, 3, 2, 4, 1, 5]) ) # [1, 2, 3, 4, 5]
print(remove_duplicates([1, 1, 1])  )            # [1]
print(remove_duplicates([])  )                   # []


#In the function I used, I created an empty list called unique_list to store the unique elements
#Then used a for loop to iterate through each element of the input list
#The if statement checks if an element is in the unique list and if not it is added to it
#Returns unique list
