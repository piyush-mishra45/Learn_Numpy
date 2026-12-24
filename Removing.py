"""
np.delete(array,index,axis = none)
flattern array
"""
import numpy as np
arr = np.array([10,3,4,5,63])
new_arr = np.delete(arr, 3)
print(new_arr)

# 2D array

import numpy as np
arr_2d = ([[1,3,4],[43,2,3]])
new_arr_2d = np.delete(arr_2d, 0 ,axis=0)
print(new_arr_2d)