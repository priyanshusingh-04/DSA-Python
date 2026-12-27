from array import *

#Slicing

arr=array('i',[1,2,3,4,5,6,7,8,9])

arr_slice=arr[1:5] #Positive Slicing.
arr_negative_slice=arr[2:-3] #Negative Slicing.
arr_rev=arr[::-1] #Reverse an array through Slicing.

for i in arr_slice:
    print(i, end=" ")

print('\n')

for j in arr_negative_slice:
    print(j, end=" ")

print('\n')

for i in arr_rev:
    print(i, end=" ")

print('\n')

#Taking array input from user
arr_user=array('i',[]) #Declaring an empty array

n=int(input("How many numbers you want to store in an array: ")) #Taking number of input from user.

for i in range (0,n): #To append user input into array created.
    arr_user.append(int(input("Enter number: ")))

print('\n')

print("User Input's are:")
for i in arr_user: #To display the elements stored in user array.
    print(i, end=" ")

print('\n')

#Searching an element index in an array

arr_index=array('i',[0,1,2,3,4,5,6,7,8,9])

print(arr_index.index(5)) #Return's the index of the search element from the search array.
