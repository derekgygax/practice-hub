# In this ungraded lab, you will

# explore the sigmoid function (also known as the logistic function)
# explore logistic regression; which uses the sigmoid function

import numpy as np
import matplotlib.pyplot as plt
from plt_one_addpt_onclick import plt_one_addpt_onclick
from lab_utils_common import draw_vthresh
plt.style.use('./deeplearning.mplstyle')

# The formula for a sigmoid function is as follows -

# 𝑔(𝑧)=1/(1+𝑒^(-z))

# In the case of logistic regression, z (the input to the sigmoid function), is the output of a linear regression model.

# In the case of a single example, 𝑧
#  is scalar.
# in the case of multiple examples, 𝑧
#  may be a vector consisting of 𝑚
#  values, one for each example.
# The implementation of the sigmoid function should cover both of these potential input formats. Let's implement this in Python.

# NumPy has a function called exp(), which offers a convenient way to calculate the exponential e^z
# of all elements in the input array (z).

# It also works with a single number as an input, as shown below.
# Input is an array. 
input_array = np.array([1,2,3])
exp_array = np.exp(input_array)

print("Input to exp:", input_array)
print("Output of exp:", exp_array)

# Input is a single number
input_val = 1  
exp_val = np.exp(input_val)

print("Input to exp:", input_val)
print("Output of exp:", exp_val)

# The sigmoid function is implemented in python as shown in the cell below.
def sigmoid(z):
    """
    Compute the sigmoid of z

    Args:
        z (ndarray): A scalar, numpy array of any size.

    Returns:
        g (ndarray): sigmoid(z), with the same shape as z
         
    """

    g = 1/(1+np.exp(-z))
   
    return g
  
# Generate an array of evenly spaced values between -10 and 10
z_tmp = np.arange(-10,11)

# Use the function implemented above to get the sigmoid values
y = sigmoid(z_tmp)

# Code for pretty printing the two arrays next to each other
np.set_printoptions(precision=3) 
print("Input (z), Output (sigmoid(z))")
print(np.c_[z_tmp, y])

# Plot z vs sigmoid(z)
fig,ax = plt.subplots(1,1,figsize=(5,3))
ax.plot(z_tmp, y, c="b")

ax.set_title("Sigmoid function")
ax.set_ylabel('sigmoid(z)')
ax.set_xlabel('z')
draw_vthresh(ax,0)

# Let's apply logistic regression to the categorical data example of tumor classification.
# First, load the examples and initial values for the parameters.


