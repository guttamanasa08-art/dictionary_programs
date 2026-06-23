#Create a dictionary for a student with name, age, and grade.
student={
    "name" : "manasa" ,
    "age"  : 24 ,
    "grade":9.8
    }
print(student)
#Print all keys in the dictionary.
print(student.keys())
#Print all values in the dictionary.
print(student.values())
for value in student.values():
    print(value)
#Add a new key "city" with value "Austin".
student.update({
    "city" :"Austin"
})
print(student)
#Update the student's age.
student.update({
    "age" : 45 
})
print(student)
#Remove a key from the dictionary.
student.pop("grade")
print(student)
#Count the number of key-value pairs without using len().
count=0
for students in student.items():
    count=count+1
    print(students)
print(count)
# Find the highest score.
scores = {
    "manasa": 85,
    "varun": 92,
    "raju": 78,
    "reddy": 95
}
high_score = max(scores.values())
print(high_score)
#Calculate the average score.
avg_score=sum(scores.values())/len(scores)
print(avg_score)

#Print only students scoring above 90.
for student,score in scores.items():
    if score>90:
     print(student,score)

