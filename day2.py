'''
a = 15
b = 4

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a**2)
print(a//b)
'''



'''
a = 20
b = 15

print(a>b)
print(a==b)
print(a!=b)
'''

'''
age = 20

print(age > 18 and age < 25)
print(age > 18 or age > 50)
print(not(age < 18))
'''


'''
age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible")
    '''


'''
num = int(input("Enter number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
    '''



'''
num = int(input("Enter number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")
    '''


'''
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(a, "is larger")
else:
    print(b, "is larger")
    '''



'''
try:
    marks = float(input("Enter marks: "))

    if 90 <= marks <= 100:
        print("Grade: A+")
    elif 80 <= marks < 90:
        print("Grade: A")
    elif 70 <= marks < 80:
        print("Grade: B")
    elif 60 <= marks < 70:
        print("Grade: C")
    elif 50 <= marks < 60:
        print("Grade: D")
    elif 0 <= marks < 50:
        print("Grade: Fail")
    else:
        print("Invalid input! Marks must be between 0 and 100.")
except ValueError:
    print("Invalid input! Please enter a numerical value.")
'''



'''
try:
    num = int(input("Enter number: "))
    if num > 0:
        print("Positive")
    elif num < 0:
        print("Negative")
    else:
        print("Zero")

    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")
except ValueError:
    print("Invalid input! Please enter an integer.")
    '''



'''
def approve_loan():
    print("Loan Approved")


def reject_loan():
    print("Loan Rejected")


try:
    salary = float(input("Enter salary: "))
    credit_score = int(input("Enter credit score: "))

    if salary > 50000 and credit_score > 700:
        approve_loan()
    else:
        reject_loan()
except ValueError:
    print("Invalid input! Please enter numerical values.")
'''


