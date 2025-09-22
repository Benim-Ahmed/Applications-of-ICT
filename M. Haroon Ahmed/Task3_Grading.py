Marks=int(input("Enter the marks of students:"))
if Marks >= 90:
    Grade='A'
elif Marks >= 75:
    Grade='B'
elif Marks >= 50:
    Grade='C'
else:
    Grade='F'
print("The Student secured Grade ",Grade)