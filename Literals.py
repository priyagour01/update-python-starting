# Literals :
# 1) String literals:

# 2): Numeric literals:

# int1 = 10 
# int2 = 10 
# print(id(int1),id(int2))
# o/p: 140709684643016 140709684643016 same memory address : immutable object

# Float literals:
# int1 = 10.5
# int2 = 10.5
# print(id(int1),id(int2))  #immutable object

# complex:
# int1 = 10.5+3j
# int2 = 10.5+3j
# print(id(int1),id(int2))   #immutable object
 

# string:
# str1 = "Priya"
# str2 = "Priya"
# print(id(str1),id(str2))    #immutable object

# List :
# l1 = ['Priya','Gour']
# l2 = ['Priya','Gour']
# print(id(l1),id(l2))  # different memory location : mutable object

# Tuple:
# t1 = ('Priya','Gour')
# t2 = ('Priya','Gour')
# print(id(t1),id(t2))  # same memory  : immutable

# Dictionary:
# d1 = {'name':'Priya','age':23}
# d2 = {'name':'Priya','age':23}
# print(id(d1),id(d2))   # different memory location : mutable object

# Set:
# s1 = {'name':'Priya','age':23}
# s2 = {'name':'Priya','age':23}
# print(id(s1),id(s2))  # different memory location : mutable object

# frozenset:
# fs1 = frozenset({'name':'Priya','age':23})
# fs2 = frozenset({'name':'Priya','age':23})
# print(id(fs1),id(fs2))    # different memory location due to unorderd collection : immutable object

# Boolean:
# bool1 = True
# bool2 = True
# print(id(bool1),id(bool2))  #same memory location : immutable object
