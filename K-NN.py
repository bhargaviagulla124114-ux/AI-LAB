
# K-Nearest Neighbors Algorithm

from math import sqrt
from collections import Counter

data = [
    ([1, 2], 'A'),
    ([2, 3], 'A'),
    ([3, 3], 'A'),
    ([6, 7], 'B'),
    ([7, 8], 'B'),
    ([8, 7], 'B')
]

def knn(test, k=3):
    distances = []

    for features, label in data:
        distance = sqrt(
            sum((a - b) ** 2
                for a, b in zip(test, features))
        )
        distances.append((distance, label))

    distances.sort()

    nearest = [label for distance, label in distances[:k]]

    return Counter(nearest).most_common(1)[0][0]

test_point = [2, 2]

prediction = knn(test_point)

print("Test Point:", test_point)
print("Predicted Class:", prediction)
