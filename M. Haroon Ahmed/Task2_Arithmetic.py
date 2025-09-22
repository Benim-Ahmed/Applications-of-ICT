Num1=int(input("Enter the 1st number:"))
Num2=int(input("Enter the 2nd number:"))
Operator=input("Enter any operator +,-,*,/,//,**,ALL:")
if Operator == '+':
    print("The sum of two numbers is:",Num1+Num2)
elif Operator == '-':
    print("The difference of two numbers is:",Num1-Num2)
elif Operator == '*':
    print("The multiplication of two numbers is:",Num1*Num2)
elif Operator == '/':
    print("The division of two numbers is(float result):",Num1/Num2)
elif Operator == "//":
    print("The division of two numbers is(integer result):",Num1//Num2)
elif Operator == "**":
    print("The answer after taking 2nd number as exponent of 1st numbers is:",Num1**Num2)
elif Operator == "ALL":
    print("The sum of two numbers is:",Num1+Num2)
    print("The difference of two numbers is:",Num1-Num2)
    print("The multiplication of two numbers is:",Num1*Num2)
    print("The division of two numbers is(float result):",Num1/Num2)
    print("The division of two numbers is(integer result):",Num1//Num2)
    print("The answer after taking 2nd number as exponent of 1st numbers is:",Num1**Num2)




