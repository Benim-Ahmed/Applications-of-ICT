# Step 1" Take user input
marks = int(input("Enter your marks (0-100):"))

# Step 3: Assign grade using if/elif/else
if marks >= 90 and marks <= 100:
    grade = "A"
elif marks >= 75 and marks < 90:
    grade = "B"
elif marks <= 50 and marks >= 0:
    grade = "F"
else:
    print("Invalid Input")

# Step 3: Display result
print("Your Grade is:", grade)         