'''''
reshape(rows,columns)specify new shape
if dimensions match
'''
import numpy as np
arr = np.array([1,2,3,4,5,6])
reshaped_arr = arr.reshape(2,3)
print(reshaped_arr)
#.ravel = return view
#.flatten = return copy
import numpy as np
arr_2d = np.array([[1,2,3],[4,5,4]])
print(arr_2d.ravel())
print(arr_2d.flatten())
