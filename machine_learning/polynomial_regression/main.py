import numpy as np
import matplotlib.pyplot as plt
from lab_utils_multi import zscore_normalize_features, run_gradient_descent_feng
np.set_printoptions(precision=2)  # reduced display precision on numpy arrays


"""
Pretty much this is saying that if you think the best representation model is something like
y=x^2 then you could plot take the square of each input point and plot that against the y
like originally x=[1,2,3] y=[1,4,9]
THEN
instead plot x=[1,4,9] y=[1,4,9]
The reason you'd go to this trouble is that linear regression can only fit straight lines.
Transforming x lets that same simple algorithm fit curves without changing the algorithm at all.
You change the input, not the model.

also can be done for transformations of x: x², x³, √x, log(x)…
"""


# create target data
# x = np.arange(0, 20, 1)
# y = 1 + x**2
# X = x.reshape(-1, 1)

# model_w,model_b = run_gradient_descent_feng(X,y,iterations=1000, alpha = 1e-2)

# plt.scatter(x, y, marker='x', c='r', label="Actual Value"); plt.title("no feature engineering")
# plt.plot(x,X@model_w + model_b, label="Predicted Value");  plt.xlabel("X"); plt.ylabel("y"); plt.legend(); plt.show()

# create target data
# x = np.arange(0, 20, 1)
# y = 1 + x**2

# # Engineer features 
# X = x**2      #<-- added engineered feature

# X = X.reshape(-1, 1)  #X should be a 2-D Matrix
# model_w,model_b = run_gradient_descent_feng(X, y, iterations=10000, alpha = 1e-5)

# plt.scatter(x, y, marker='x', c='r', label="Actual Value"); plt.title("Added x**2 feature")
# plt.plot(x, np.dot(X,model_w) + model_b, label="Predicted Value"); plt.xlabel("x"); plt.ylabel("y"); plt.legend(); plt.show()

# create target data
# x = np.arange(0, 20, 1)
# y = x**2

# # engineer features .
# X = np.c_[x, x**2, x**3]   #<-- added engineered feature

# model_w,model_b = run_gradient_descent_feng(X, y, iterations=10000, alpha=1e-7)

# plt.scatter(x, y, marker='x', c='r', label="Actual Value"); plt.title("x, x**2, x**3 features")
# plt.plot(x, X@model_w + model_b, label="Predicted Value"); plt.xlabel("x"); plt.ylabel("y"); plt.legend(); plt.show()

# create target data
# x = np.arange(0, 20, 1)
# y = x**2

# # engineer features .
# X = np.c_[x, x**2, x**3]   #<-- added engineered feature
# X_features = ['x','x^2','x^3']

# fig,ax=plt.subplots(1, 3, figsize=(12, 3), sharey=True)
# for i in range(len(ax)):
#     ax[i].scatter(X[:,i],y)
#     ax[i].set_xlabel(X_features[i])
# ax[0].set_ylabel("y")
# plt.show()


# Your intuition is right. In this example you're literally doing to x what was done to make y, so of course it lines up. The lab built y from x², so it already knew the answer.

# The reason it isn't pointless is that in real problems you don't know the formula behind y. You just have data, like house size vs. price, that looks curved. Then the steps are:

# Guess some transformations of x: x², x³, √x, log(x)…
# Check which one makes the plot against y straightest.
# Feed that feature to linear regression.
# A straight plot means you've guessed the right shape of the relationship. The toy example only demonstrates that check on a case where the answer is known.

# The reason you'd go to this trouble is that linear regression can only fit straight lines. Transforming x lets that same simple algorithm fit curves without changing the algorithm at all. You change the input, not the model.



# Scaling Features
# create target data
# x = np.arange(0,20,1)
# X = np.c_[x, x**2, x**3]
# print(f"Peak to Peak range by column in Raw        X:{np.ptp(X,axis=0)}")

# # add mean_normalization 
# X = zscore_normalize_features(X)     
# print(f"Peak to Peak range by column in Normalized X:{np.ptp(X,axis=0)}")

# x = np.arange(0,20,1)
# y = x**2

# X = np.c_[x, x**2, x**3]
# X = zscore_normalize_features(X) 

# model_w, model_b = run_gradient_descent_feng(X, y, iterations=100000, alpha=1e-1)

# plt.scatter(x, y, marker='x', c='r', label="Actual Value"); plt.title("Normalized x x**2, x**3 feature")
# plt.plot(x,X@model_w + model_b, label="Predicted Value"); plt.xlabel("x"); plt.ylabel("y"); plt.legend(); plt.show()

# COMPLEX FUNCTIONS
x = np.arange(0,20,1)
y = np.cos(x/2)

X = np.c_[x, x**2, x**3,x**4, x**5, x**6, x**7, x**8, x**9, x**10, x**11, x**12, x**13]
X = zscore_normalize_features(X) 

model_w,model_b = run_gradient_descent_feng(X, y, iterations=1000000, alpha = 1e-1)

plt.scatter(x, y, marker='x', c='r', label="Actual Value"); plt.title("Normalized x x**2, x**3 feature")
plt.plot(x,X@model_w + model_b, label="Predicted Value"); plt.xlabel("x"); plt.ylabel("y"); plt.legend(); plt.show()











