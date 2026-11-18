# Given the array: arr = np.array([5, 10, 15, 20, 25, 30, 35, 40, 45, 50]) Perform the following: 
# 1. Extract the first 5 elements. 
# 2. Extract the last 4 elements. 
# 3. Extract elements from index 2 to 6. 
# 4. Extract every second element. 
# 5. Reverse the array u
import numpy as np
from numpy import array
arr = np.array([5, 10, 15, 20, 25, 30, 35, 40, 45, 50])
print("the first 5 elements",arr[:6])
print("the last 5 elments",arr[-4:])
print("the elements from index 2 to 6:",arr[2:7])
print("every second element:",arr[::2])
print("reverse the array:",arr[::-1])