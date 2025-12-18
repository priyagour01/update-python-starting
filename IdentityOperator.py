# this operator compares the memory location (address) to two element or (variable or object)
# with these operator we will be able to know wether the two objects are pointing to the same location or not . 
# the memory location of the object can be seen using the id() function

# a = 25
# b = 25
# print(id(a))
# print(id(b))

# there are two type identity operator
# 1) is and 2) is not
# a = 25
# b = 25
# print(a is b)
# print(id(a))
# print(id(b))

a = 25
b = 20
print(a is b)  #False
print(id(a))  
print(id(b))  