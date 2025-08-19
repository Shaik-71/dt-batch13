import numpy as np

arr = np.array([10, 20, 30, 40, 50])

arr2d = np.array([[10, 20, 30, 40],[50, 60, 70, 80],[90, 100, 110, 120]])

print(arr[1:4])
print(arr[:3])
print(arr[::2])

print(arr2d[0:2, 1:2])
print(arr2d[:, 0])
