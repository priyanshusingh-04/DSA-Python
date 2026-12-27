from numpy import *

arr=array([1,2,3,4,5,6,7,8,9,10.5,'a'])

for i in arr:
    print(i, end=" ")

arr2=array([1,2,3,4,5,6,7,8,9,10], float) #TypeCasting is done here.
print('\n')

#Linspace

arr3=linspace(10,20,10) #In how many parts i want to divide it first and last both elements are inclded.

for i in arr3:
    print(i, end=" ")

print('\n')

#Arange
arr4=arange(10,20,2) #How many steps i want in between last element is not included.

for i in arr4:
    print(i, end=" ")

print('\n')


#logspace

arr5=logspace(10,20,2)

for i in arr5:
    print(i, end=" ")

print('\n')


#zeros
arr6=zeros(20)

for i in arr6:
    print(i, end=" ")

print('\n')


#ones
arr7=ones(20)

for i in arr7:
    print(i, end=" ")

print('\n')