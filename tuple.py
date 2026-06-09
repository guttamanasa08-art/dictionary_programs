mytuple=(5, 8, 9, 21, 25)
print(mytuple)
# Print the first and last element.
print(mytuple[0])
print(mytuple[4])
#Count the number of elements without using len().
count=0
for i in mytuple:
    count=count+1
    print("current element" ,count)
print("total no of elements :" , + count)    

#Find the maximum value in a tuple.
print(max(mytuple))
#Find the minimum value in a tuple.
print(min(mytuple))

#Occurances
mytuple=(5, 8, 9, 21, 25,5,19,16,5)
print(mytuple.count(5))

#Convert a tuple into a list.
mytuple=(5, 8, 9, 21, 25,5,19,16,5)
conversion= list(mytuple)
print(conversion)

#Convert a list into a tuple.

mylist=[5, 8, 9, 21, 25,5,19,16,5]
newtuple= tuple(mylist)
print(newtuple)

#Unpack a tuple.
newtuple = ["manasa" , "varun" , "raju"]
[tall , white , black ] = newtuple
print(tall)

#Find the sum of all numbers in a tuple.
mytuple=(5, 8, 9, 21, 25)
y=list(mytuple)
print(sum(mytuple))
print(y)
mytuple=tuple(y)
print(mytuple)