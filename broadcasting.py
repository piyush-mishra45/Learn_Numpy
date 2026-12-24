#using python
prices = [100,200,300]
discount = 10
final_prices = []
for price in prices:

    final_price = price - (price*discount/100)
    final_prices.append(final_price)
print(final_prices)    

# using numpy
import numpy as np
prices = np.array([100,200,300])
discount = 10
final_prices = prices - (prices * discount/100)
print(final_prices)
# single broadcasting
import numpy as np
arr = np.array([10,20,30])
result = arr*2
print(result)
#1d_2d array
import numpy as np
matrix = np.array([[1,2,3],[3,4,5]])
vector = ([10,20,30])
result = matrix+vector
print(result)