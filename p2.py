#creating sequence of number in numpy
#arange()
#arange(start,stop,step)
import numpy as np
arr = np.arange(1,10,3)
print(arr)

#creating identity matrices
#eye(size)
import numpy as np
identity_matrices = np.eye(4)
print(identity_matrices)

# find shape
import numpy as np
arr_2d = np.arr([[2,3,4],
                 [4,5,6]])
print(arr_2d.shape)

#size
import numpy as np
arr = np.arr([[1,2,4],[2,5,6]])
print(arr.size)

#ndim
import numpy as np
arr_1d = np.array([1,3,4])
arr_2d = np.arr([[2,5,6],[3,5,7]])
arr_3d = np.arr([[[1,3],[3,4],[4,5],[3,4]]])
print(arr_1d.ndim)
print(arr_2d.ndim)
print(arr_3d.ndim)

#data type
import numpy as np
arr = np.arr([10,30.5,34.6])
print(arr.dtype)

# change data type
import numpy as np
arr = np.array([1,3.4,34.5])
int_arr = arr.astype(int)
print(int_arr)
print(int_arr.dtype)