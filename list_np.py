# creating arrays from py list
import numpy as np
arr = np.array([1,2,3,4])
print(arr)
#with default values
#np.zero(shape) (3) fir id, (3,3) 2d
import numpy as np
zeros_array = np.zeros((2,3))
print(zeros_array)
#ones(shape)
import numpy as np
ones_array = np.ones((2,3))
print(ones_array)
#full(shape,value)
import numpy as np
filled_array = np.full((2,2),7)
print(filled_array)