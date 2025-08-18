import numpy as np

arr1 = np.zeros((3,4),dtype=int)
print(arr1)

arr2 = np.ones((4,5),dtype=float)
print(arr2)

arr3 = np.full((4,5),7)
print(arr3)

arr4 = np.eye(3,dtype = int)
print(arr4)

print("array 1: ",arr1)
print("shape: ",arr1.shape)
print("dimensions: ",arr1.ndim)
print("size: ",arr1.size)
print("data type: ",arr1.dtype)
        