mylist = ["apple", "banana", "mango","orange","guava"]
print(mylist)
mylist.append("mango")
print(mylist)
mylist.remove("banana")
print(mylist)
#finding the length without using length function
count=0
for fruit in mylist:
    count= count+1
    print("length:" , count)
print("length:" , count)

#Print all elements using a for loop.
for i in mylist:
    print(i)

#Find the largest number in a list without using max().   

nums = [25,34,67,89,78]
largest= nums[0]
for i in range(len(nums)):
    if(nums[i]>=largest):
       largest=nums[i]
       print("current largest num:" , + largest)
print(largest)

#Find the smallest number in a list without using min().

nums = [67,89,78,25,34]
smallest= nums[0]
for i in range(len(nums)):
    if(nums[i]<=smallest):
       smallest=nums[i]
       print("current smallest num:" , + smallest)
print(smallest)

#Count how many times a number appears in a list.

list = [2,3,7,6,5,4,6,5]
count=0
result_num = 5
for i in range(len(list)):
    if(list[i]==result_num):
        count=count+1
    print("current value:", + count)
print("number of times 5 appear in the list is :" , + count)        

# Create a new list containing squares of numbers. 
mynum  = [3, 6, 8, 9 ]
newlist =[]
for i in mynum:
    (newlist.append(i*i))
print(newlist)

#Reverse a list without using reverse().
rlist = [2, 3, 7 ,8]
new_reverse=(rlist[::-1])
print(new_reverse)
