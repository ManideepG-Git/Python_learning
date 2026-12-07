
list1 =[1,2,5,3,4,2,5,6,7,8]
list2 =[1,2,3,4,5,2,4,9,10,6]

common = set(list1)&set(list2)

common_elements = sorted(common)

print("Elements which are common in both lists are : ",common_elements,end=" ")