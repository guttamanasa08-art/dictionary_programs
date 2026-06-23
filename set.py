colors= { "Blue", "Green" , "Orange", "Purple" }
#Add "Yellow" to the set.
colors.add("yellow")
print(colors)
# Remove "Blue" from the set.
colors.remove("Blue")
print(colors)
#Check whether "Green" exists in the set.
print("Green" in colors)
#Print all elements using a for loop.
for x in colors:
    print(x)
#Find common elements between two sets.
colors2={"Blue","red","Orange","black"}
colors3=colors.intersection(colors2)
print(colors3)
#Find all unique values. # Find the union of two sets.
colors4=colors.union(colors2)
print(colors4)
#Find the difference between two sets.
colors5=colors.difference(colors2)
print(colors5)
#Count unique words in a sentence.

colors6=" blue red green orange blue red yellow "
print(len(set(colors6.split())))