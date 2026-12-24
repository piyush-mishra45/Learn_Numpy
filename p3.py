#array{index}1D
#array[row,column]2D
import numpy as np
arr = np.array([10,2,3,5,3,8])
print(arr[0])
#slicing
#arr[start:end] 
import numpy as np
arr = np.array([10,20,30,40,50])
print(arr[1:5])
print(arr[::2])# every second element
print(arr[::-1])# reverse
#fancy indexing : selecting multiple elements at once time
import numpy as np
arr = np.array([10,34,56,7,88,65,4,5,4])
print(arr[[1,3,4]])
print(arr[arr >35]) #boolean indexing
