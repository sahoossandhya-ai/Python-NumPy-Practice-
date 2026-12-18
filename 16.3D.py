import numpy as np

#Create a 2D array with 2 rows and 3 columns
arr=np.array([
   [
     [1,2,3],
    [4,5,6]
],
[
    [7,8,9],
    [10,11,12]
],
])

#Display the array
print(arr)
print("Dimensions:",arr.ndim)
print("shape:",arr.shape)