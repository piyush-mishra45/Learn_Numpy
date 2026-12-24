"""
np.insert(array,index,value)
array- original array
index -
value -
axis -
axis = 0,row-wise
axis = 1 column-wise"""
import numpy as np
arr = np.array([10,23,45,67,89,9,6,5])
print(arr)
new_arr = np.insert(arr, 2, 100)
print(new_arr)
#2D Array
import numpy as np
arr_2d = ([[1,2],[3,4]])
print(arr_2d)
new_arr_2d = np.insert(arr_2d,1, [5,6], axis=0)
print(new_arr_2d)
# append function
import numpy as np
arr = np.array([10,34,5,6])
new_arr = np.append(arr,[13,56,78])
print(new_arr)