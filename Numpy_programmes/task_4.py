# Given the following array: arr = np.array([ [1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16] ]) Perform the following: 
# 1. Extract the first two rows. 
# 2. Extract the last two columns. 
# 3. Extract the first two rows and first two
import numpy as np
from numpy import array
arr = np.array([ [1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16] ])
print("the first two rows:",arr[:2,:])
print("the last two columns:",arr[:,:2])
print("the first two rows and first two columns:",arr[:2,:2])
