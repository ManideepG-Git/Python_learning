from array import *
'''This program demonstrates how to create an array and store values in it. It also shows how to retrieve the 
values stored in the array.'''

arr=array('i')
print('Enter the number of elements you want to store in an array: ')
n=int(input())
for i in range(n):
    print('Enter the next value: ')
    x=int(input())

    arr.append(x)

print('The values stored in the array are: ')
for a in arr:
    print(a)

print('The values stored in the array in list format are: ')

print(arr.tolist())

arr1=array(arr.typecode,(a for a in arr))

arr[1] = 100

print(arr1.tolist())
print(arr.tolist())
