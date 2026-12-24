#shape
import numpy as np
arr_2d = np.array([[1,2,3],
                   [4,5,6]])
print(arr_2d.shape)
#size
import numpy as np
arr_2d = np.array([[1,2,3],
                   [4,5,6]])
print(arr_2d.size)
# ndim
import numpy as np
arr_2d = np.array([[1,2,3],
                   [4,5,6]])
print(arr_2d.ndim)
# data type
import numpy as np
arr_2d = np.array([[1,2,3],
                   [4,5.6,6]])
print(arr_2d.dtype)
# change data type
int_arr = arr_2d.astype(int)
print(int_arr)
print(int_arr.dtype)