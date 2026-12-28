from numpy import *

#Zero dimension array
zero = array(10)
print(zero)

#One dimensioni array
one = array([1,2,3])

for x in one:
    print(x, end=" ")
print('\n')


#Two dimension Array(Collection of one dimensional array)

two = array(([1,2,3], [4,5,6], [7,8,9]))
for x in two:
    print(x)

print('\n')


#Three dimensional Array(Collection of two dimensional arary)

three = array([[[1,2], [3,4]], [[5,6], [7,8]]])
for x in three:
    print(x)

print('\n')
