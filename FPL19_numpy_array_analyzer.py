
import numpy as np

n = int(input())
numbers = list(map(int, input().split()))

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", np.mean(arr))
print("Elements at indices 1, 3, 5:", arr[1::2])

result = arr + 5

print("Array after adding 5:", result)
print("New Mean: {:.2f}".format(np.mean(result)))
