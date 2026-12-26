from array import *

var = array('i',[5,10,15,20,25,30])
var.insert(0,0) #Does not delete old values just shift them to the right side.
var.append(35) #Add the new elements to the last of the array.
var[0]=1 #Replaces the value of the first element with the new value.

for i in range(0,5):
    print(var[i],end=" ")

print('\n')

for i in range(0,len(var)):
    print(var[i], end=" ")

print('\n')

for i in var:
    print(i, end=" ")

print('\n')

print("Array TypeCode:",var.typecode,'\n')


rev = var[::-1]

for i in rev:
    print(i, end=" ")

print('\n')

for i in var:
    print(i, end=" ")

print('\n')

copyArray = array(var.typecode,(x for x in var))#Copy's all the elements from the previous array
print("Copy Array")
for i in copyArray:
    print(i, end=" ")