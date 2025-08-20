def add(P,Q):
    return P+Q
def subtract(P,Q):
    return P-Q
def mutiply(P,Q):
    return P*Q
def divide(P,Q):
    return P/Q

#now we will take all imputs from user
print ("Please select the operation.")
print ("a. Add")
print ("b. Subtract")
print ("c. Multiply")
print ("d. Divide")

choice = input("Please enter choice (a/b/c/d): ")

num_1 = int (input ("Please enter the first number: "))
num_2 = int (input ("Please enter the second number: "))

if choice == 'a':
    print (num_1, "+", num_2, "=", add(num_1, num_2))

elif choice == 'b':
    print (num_1,"-", num_2, "=", subtract(num_1, num_2))

elif choice == 'b':
    print (num_1,"*", num_2, "=", mutiply(num_1, num_2))

elif choice == 'b':
    print (num_1,"/", num_2, "=", divide(num_1, num_2))
else:
    print("this is a invalid print")