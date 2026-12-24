list1 = [1,2,3]
list2 = [4,5,6]
result = [x+y for x,y in zip(list1,list2)]
print(result)
#fast vectorization using numpy
import numpy as np
arr1 = np.array([1,2,3])
arr2 = np.array([3,2,3])
result = arr1+arr2
print(result)
#multiplication
import numpy as np
arr = np.array([11,20,30])
multiplied = arr*3
print(multiplied)
