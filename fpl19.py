import numpy as np

n = int(input())
arr = np.array(list(map(int, input().split()))[:n])

print(f"Maximum: {np.max(arr)}")
print(f"Minimum: {np.min(arr)}")
print(f"Mean: {np.mean(arr):.2f}")
print(f"Elements at indices 1, 3, 5, ...: {arr[1::2]}")
print(f"Array after adding 5: {arr + 5}")

"""
Sample 1:
Input:
5
10 20 30 40 50
Output:
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at indices 1, 3, 5, ...: [20 40]
Array after adding 5: [15 25 35 45 55]

Sample 2 (Negative numbers and zero):
Input:
6
-10 0 5 -3 8 -2
Output:
Maximum: 8
Minimum: -10
Mean: -0.33
Elements at indices 1, 3, 5, ...: [ 0 -3 -2]
Array after adding 5: [-5  5 10  2 13  3]

Sample 3 (n = 2):
Input:
2
7 7
Output:
Maximum: 7
Minimum: 7
Mean: 7.00
Elements at indices 1, 3, 5, ...: [7]
Array after adding 5: [12 12]
"""