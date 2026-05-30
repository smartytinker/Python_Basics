marks = [88, 72, 95, 71, 79]

marks.append(91)        #O(1)
print(marks)

marks.insert(2, 55)     #O(n)
print(marks)

marks.pop()             #O(1)
marks.pop(2)            #O(n)
print(marks)

marks.remove(88)        #O(n)
print(marks)

print("************************")

#Slicing
marks = [88, 72, 95, 71, 79]
print(marks[1:4])
print(marks[::-1])

