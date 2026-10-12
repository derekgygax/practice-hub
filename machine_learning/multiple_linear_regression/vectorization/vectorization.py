
# # https://numpy.org/doc/stable/
# # https://numpy.org/doc/stable/user/basics.broadcasting.html

import numpy as np    # it is an unofficial standard to use np for numpy
import time


# ## DEFINING VECTORS
# # NumPy routines which allocate memory and fill arrays with value
# # NOTE: the ; here is NOT a usual python thing but works
# a = np.zeros(4);                print(f"np.zeros(4) :   a = {a}, a shape = {a.shape}, a data type = {a.dtype}")
# a = np.zeros((4,));             print(f"np.zeros(4,) :  a = {a}, a shape = {a.shape}, a data type = {a.dtype}")
# a = np.random.random_sample(4); print(f"np.random.random_sample(4): a = {a}, a shape = {a.shape}, a data type = {a.dtype}")

# # NumPy routines which allocate memory and fill arrays with value but do not accept shape as input argument
# a = np.arange(4.);              print(f"np.arange(4.):     a = {a}, a shape = {a.shape}, a data type = {a.dtype}")
# a = np.random.rand(4);          print(f"np.random.rand(4): a = {a}, a shape = {a.shape}, a data type = {a.dtype}")

# # NumPy routines which allocate memory and fill with user specified values
# a = np.array([5,4,3,2]);  print(f"np.array([5,4,3,2]):  a = {a},     a shape = {a.shape}, a data type = {a.dtype}")
# a = np.array([5.,4,3,2]); print(f"np.array([5.,4,3,2]): a = {a}, a shape = {a.shape}, a data type = {a.dtype}")

# ## OPERATIONS ON VECTORS
# # Indexing means referring to an element of an array by its position within the array.
# # Slicing means getting a subset of elements from an array based on their indices.
# #vector indexing operations on 1-D vectors
# a = np.arange(10)
# print(a)

# #access an element
# print(f"a[2].shape: {a[2].shape} a[2]  = {a[2]}, Accessing an element returns a scalar")

# # access the last element, negative indexes count from the end
# print(f"a[-1] = {a[-1]}")

# #indexs must be within the range of the vector or they will produce and error
# try:
#     c = a[10]
# except Exception as e:
#     print("The error message you'll see is:")
#     print(e)
    
# #vector slicing operations [start:stop:step].
# a = np.arange(10)
# print(f"a         = {a}")

# #access 5 consecutive elements (start:stop:step)
# c = a[2:7:1];     print("a[2:7:1] = ", c)

# # access 3 elements separated by two 
# c = a[2:7:2];     print("a[2:7:2] = ", c)

# # access all elements index 3 and above
# c = a[3:];        print("a[3:]    = ", c)

# # access all elements below index 3
# c = a[:3];        print("a[:3]    = ", c)

# # access all elements
# c = a[:];         print("a[:]     = ", c)

# a = np.array([1,2,3,4])
# print(f"a             : {a}")
# # negate elements of a
# b = -a 
# print(f"b = -a        : {b}")

# # sum all elements of a, returns a scalar
# b = np.sum(a) 
# print(f"b = np.sum(a) : {b}")

# b = np.mean(a)
# print(f"b = np.mean(a): {b}")

# #NOTE: This multiplies each one by 2
# b = a*2
# print(f"b = a**2      : {b}")

# # NOTE: This squares each one, so ^2
# b = a**2
# print(f"b = a**2      : {b}")


# ## VECTOR VECTOR operations
# # 𝑐𝑖=𝑎𝑖+𝑏𝑖 (vectors MUST be same size)
# a = np.array([ 1, 2, 3, 4])
# b = np.array([-1,-2, 3, 4])
# print(f"Binary operators work element wise: {a + b}")

# #try a mismatched vector operation
# c = np.array([1, 2])
# try:
#     d = a + c
# except Exception as e:
#     print("The error message you'll see is:")
#     print(e)
    
    
# a = np.array([1, 2, 3, 4])

# # multiply a by a scalar
# b = 5 * a 
# print(f"b = 5 * a : {b}")

# # DOT product
# # The dot product multiplies the values in two vectors element-wise and then sums the result. 
# # Vector dot product requires the dimensions of the two vectors to be the same.
# # Dot product using a for loop
# def my_dot(a, b): 
#     """
#    Compute the dot product of two vectors
 
#     Args:
#       a (ndarray (n,)):  input vector 
#       b (ndarray (n,)):  input vector with same dimension as a
    
#     Returns:
#       x (scalar): 
#     """
#     x=0
#     for i in range(a.shape[0]):
#         x = x + a[i] * b[i]
#     return x
  
# # test 1-D
# a = np.array([1, 2, 3, 4])
# b = np.array([-1, 4, 3, 2])
# print(f"my_dot(a, b) = {my_dot(a, b)}")

# # Now NumPy own dot product
# # test 1-D
# a = np.array([1, 2, 3, 4])
# b = np.array([-1, 4, 3, 2])
# c = np.dot(a, b)
# print(f"NumPy 1-D np.dot(a, b) = {c}, np.dot(a, b).shape = {c.shape} ") 
# c = np.dot(b, a)
# print(f"NumPy 1-D np.dot(b, a) = {c}, np.dot(b, a).shape = {c.shape} ")

# # NOTE: We use NumPy because it is A LOT faster. a LOT LOT LOT!!!
# # This is beacuse it uses the computers internals to do things
# # in parallel rather than in order like the loop
# # Breakdown of :.4f:
# # : — starts the format spec
# # .4 — 4 digits after the decimal
# # f — fixed-point (not scientific notation)

# np.random.seed(1)
# a = np.random.rand(10000000)  # very large arrays
# b = np.random.rand(10000000)

# tic = time.time()  # capture start time
# c = np.dot(a, b)
# toc = time.time()  # capture end time

# print(f"np.dot(a, b) =  {c:.4f}")
# print(f"Vectorized version duration: {1000*(toc-tic):.4f} ms ")

# tic = time.time()  # capture start time
# c = my_dot(a,b)
# toc = time.time()  # capture end time

# print(f"my_dot(a, b) =  {c:.4f}")
# print(f"loop version duration: {1000*(toc-tic):.4f} ms ")

# del(a);del(b)  #remove these big arrays from memory



## Vector Vector operations will appear frequently in course 1. Here is why:
# Going forward, our examples will be stored in an array, X_train of dimension (m,n). This will be explained more in context, but here it is important to note it is a 2 Dimensional array or matrix (see next section on matrices).
# w will be a 1-dimensional vector of shape (n,).
# we will perform operations by looping through the examples, extracting each example to work on individually by indexing X. For example:X[i]
# X[i] returns a value of shape (n,), a 1-dimensional vector. Consequently, operations involving X[i] are often vector-vector.

# show common Course 1 example
# X = np.array([[1],[2],[3],[4]])
# w = np.array([2])
# c = np.dot(X[1], w)

# print(f"X[1] has shape {X[1].shape}")
# print(f"w has shape {w.shape}")
# print(f"c has shape {c.shape}")

### MATRICES
# Create matrix
# A tuple is a fixed, immutable group of values (often different types, like a record); an array/list is a resizable, mutable sequence of values (usually the same type, like a collection).

# a = np.zeros((1, 5))                                       
# print(f"a shape = {a.shape}, a = {a}")                     

# a = np.zeros((2, 1))                                                                   
# print(f"a shape = {a.shape}, a = {a}") 

# a = np.random.random_sample((1, 1))  
# print(f"a shape = {a.shape}, a = {a}") 


# NumPy routines which allocate memory and fill with user specified values
# a = np.array([[5], [4], [3]]);   print(f" a shape = {a.shape}, np.array: a = {a}")
# a = np.array([[5],   # One can also
#               [4],   # separate values
#               [3]]); #into separate rows
# print(f" a shape = {a.shape}, np.array: a = {a}")

## OPERATIONS ON MATRICES
#vector indexing operations on matrices
# RESHAPE
# http://numpy.org/doc/stable/reference/generated/numpy.reshape.html
# print(np.arange(6))
# a = np.arange(6).reshape(-1, 2)   #reshape is a convenient way to create matrices. HOW IT WORKS BELOW
# a = np.arange(6).reshape(3, 2) SAME SAME as the above line ... you are just defining everything there explicitly
# print(a)
# print(f"a.shape: {a.shape}, \na= {a}")

# Reshape
# The previous example used reshape to shape the array.
# a = np.arange(6).reshape(-1, 2)
# This line of code first created a 1-D Vector of six elements. It then reshaped that vector into a 2-D array using the reshape command. This could have been written:
# a = np.arange(6).reshape(3, 2)
# To arrive at the same 3 row, 2 column array. 
# The -1 argument tells the routine to compute the number of rows given the size of the array and the number of columns.
# It will FAIL if the number of elements isn't divisible by the number of columns

#access an element
# print(f"\na[2,0].shape:   {a[2, 0].shape}, a[2,0] = {a[2, 0]},     type(a[2,0]) = {type(a[2, 0])} Accessing an element returns a scalar\n")

#access a row
# print(f"a[2].shape:   {a[2].shape}, a[2]   = {a[2]}, type(a[2])   = {type(a[2])}")

# SLICING
# a[x, y] [start:stop:step] can use on different indices of the arrays by following order. see last example
#vector 2-D slicing operations 
a = np.arange(20).reshape(-1, 4)
print(f"a = \n{a}")

#access 5 consecutive elements (start:stop:step)
print("a[0, 2:7:1] = ", a[0, 2:7:1], ",  a[0, 2:7:1].shape =", a[0, 2:7:1].shape, "a 1-D array")

#access 5 consecutive elements (start:stop:step) in two rows
print("a[:, 2:7:1] = \n", a[:, 2:7:1], ",  a[:, 2:7:1].shape =", a[:, 2:7:1].shape, "a 2-D array")

# access all elements
print("a[:,:] = \n", a[:,:], ",  a[:,:].shape =", a[:,:].shape)

# access all elements in one row (very common usage)
print("a[1,:] = ", a[1,:], ",  a[1,:].shape =", a[1,:].shape, "a 1-D array")
# same as
print("a[1]   = ", a[1],   ",  a[1].shape   =", a[1].shape, "a 1-D array")
print(a[1:3, 1:3])