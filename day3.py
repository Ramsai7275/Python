'''
#Literals,Punctuators,Operators..

#Literals -->These are the constants assigned to a variables
name = 'Ram'
age = 22
price = 45.54
validation = True
print(price)
print(type(price)) #returns the datatype of an object
print(type(validation))
'''
#Punctuators --> They help us in storing data -->[ ],( ),{ }
#[ ] --> Lists ; ( ) --> Tuples ; { } --> disctionaries and sets

#Operators --> Operators perform operations over operands
# --> +, -, *, /, **, % (modulus), //
'''
price = 1250
discount = 0.10
tax = 0.05 
final_bill = (price -(price*discount))
new_bill =final_bill+ final_bill*tax
print (new_bill)
'''
#datatypes --> Built-in datatypes --> Numeric datatypes, Boolean datatype,
#none type, sequences (collections) -->strings, lists, tuples, sets, dictionaries
#(Mapping)

#Python by default allows type (Implicit)

#Numeric --> int, float, complex
#integer -->fixed quantities
'''
age = 22
print(age)
print(type(age))
'''
#float -->discount, prices, temp, pressure, humidity...
'''
rainfall=12.5
print(rainfall)
print(type (rainfall))
'''

#complex --> real and imaginary ===> we use j instead of i for imaginary <===
'''
data = 3+2j
print(data)
print(type(data))
'''

#Boolean --> Validations True/False
'''
valid = True
print(valid)
print(type(valid))
'''

#Typecasting --> Converting one type to another type
#int --> float, complex, boolean
#Every built-in datatype is a built-in function..
'''
age=9
b=float(age)
print(b)
print(type(b))
c=float(2)
d=float()
print(c)
print(d)
e=complex(age) # ===> converting to complex type... <===
print(e)
f=bool(age) # ===> bool(anything) ---> True ; bool(nothing) ---> False <===
print(f)
print(type(f))
'''

