#[] - list , 
#Store marks of five students in a Python list
marks=[35,40,25,60,75]#5values

#create an empty list to store incresed marks 
updated_marks=[]

#Increase each student's marks by 5 
for mark in marks:
    updated_marks.append(mark+5)

#Display the Original and Updated marks
print("Original Marks:",mark)
print("Updated Marks:  ",updated_marks)

marks=[35,40,25,60,75]
# Iteration: mark = 35 --> updated_marks = [35+5] --> updated_marks = [40]
# Iteration: mark = 40 --> updated_marks = [40,40+5] --> updated_marks = [40,45]
# Iteration: mark = 25 --> updated_marks = [40,45,25+5] --> updated_marks = [40,45,30]
# Iteration: mark = 25 --> updated_marks = [40,45,30,60+5] --> updated_marks = [40,45,30,65]
# Iteration: mark = 25 --> updated_marks = [40,45,30,65,75+5] --> updated_marks = [40,45,30,65,80]



