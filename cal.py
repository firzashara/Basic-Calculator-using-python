#Function to add two numbers 
def add(x,y):
    return x+y

#Function to subtract two numbers 
def sub(x,y):
    return x-y

#Function to multiply two numbers 
def multiply(x,y):
    return x*y

#Function to devide two numbers 
def devide(x,y):
    if y==0:
        return "Error! Devision by zero not allowed"
    else:
        return x/y
    
def calculator():
    print("Select an operation:")
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Devide")
    
    while True:
        #Take input from the user
        choice=input("Enter choices (1/2/3/4): ")
        
        #Check if the input is one of the four options 
        if choice in ['1','2','3','4']:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            
            if choice == "1":
                print(f"{num1} + {num2} = {add(num1,num2)}")
                
            if choice == "2":
                print(f"{num1} - {num2} = {sub(num1,num2)}")
                
            if choice == "3":
                print(f"{num1} * {num2} = {multiply(num1,num2)}")
                
            if choice == "4":
                print(f"{num1} / {num2} = {devide(num1,num2)}")
 
        #Option to exit the loop
        next_calculation= input("Do you want to perform another calculation? (yes/no) ")
        if next_calculation.lower() == 'no' : 
            
            print("Exiting Calculator!!")
            break
        
#Call the calculator function
calculator()



