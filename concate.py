"""
np.concatenate(array1, array2), axis = 0)
axis0 = vertical stacking
axis1 = horizontal stocking
"""
import numpy as np
arr1 = np.array([1,3,4])
arr2 = np.array([4,5,6])
new_arr = np.concatenate((arr1,arr2))
print(new_arr)