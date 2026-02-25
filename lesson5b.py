# functions with parameters 
# example 1 
def greeting (name) :
    print("Good Morning" ,name)
# call the function
greeting ("Joshua") 
# example 2 
def addition (num1,num2) :
    answer=num1+num2
    print("the sum is" , answer)
# call the function
addition (60,140) 
# NB: A function is a reusable block of code that performs a specific task
addition(900,700)
addition(1500,400)
addition(-160,-40)
# assignment
# functions with parameters 
# 1.Subtraction
def subtraction (num1,num2) :
    answer=num1-num2
    print("the difference of the numbers is",answer)
# call the function
# 2.Division
def division (num1,num2) :
    answer=num1/num2
    print("the divident is" ,answer)
# call the function
division(120,60) 
# 3.multiplication 
def multiplication (num1,num2) :
    answer=num1*num2
    print("the product is" ,answer)
# call the function
multiplication(120,60)
# 4.Simple interest 
def multiplication (p,r,t) :
    answer=p*r*t
    print("the product is" , answer)
# call the function
multiplication(10000,0.02,2.5)
# 5.Area of triangle 
multiplication (0.5,10,30)  
# 6.Body Mass Index 
def calculate_bmi(weight_kg,height_m) :
    answer=weight_kg/height_m**2
    print("ans", answer)
# call the output 
calculate_bmi(80,5)