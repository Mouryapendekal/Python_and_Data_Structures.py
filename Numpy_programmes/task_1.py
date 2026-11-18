#Create a NumPy array containing numbers from 10 to 50. Perform the following operations: 
# 1. Print the array. 
# 2. Print the number of elements. 
# 3. Print the data type. 4. Print the dimension of the array.
import numpy as np
from numpy import array
s=np.arange(10,51)
print("the array is:",s)
print("the number of elements:",s.shape)
print("the data type is",s.dtype)
print("the dimension of the array :",s.ndim)