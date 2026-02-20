"""
Problem 3: Removing Outliers (k-th Nearest Neighbor Distance)
Find the k-th closest point to query q in O(n) expected time using Quickselect.
"""

import random


def knn_distance(arr, q, k):
    """
    Return (distance, value) of the k-th closest point to q in arr.
    k=1 means the closest point.
    
    Expected time complexity: O(n)
    May modify arr.
    """
    if not arr or k < 1 or k > len(arr):
        raise ValueError("Invalid input")
    
    # Create list of (distance, value) pairs
    pairs = [(abs(x - q), x) for x in arr]
    
    # Quickselect to find k-th smallest by distance (1-indexed)
    # We need the element at rank k (1-indexed), so index k-1 in 0-indexed
    distance, value = quickselect_kth(pairs, k - 1)
    
    return (distance, value)


def quickselect_kth(pairs, k):
    """
    Find the (k+1)-th smallest element in pairs by the first component (distance).
    Returns the (distance, value) pair.
    """
    if len(pairs) == 1:
        return pairs[0]
    
    # Random pivot
    pivot_idx = random.randint(0, len(pairs) - 1)
    pivot = pairs[pivot_idx]
    pivot_dist = pivot[0]
    
    # Partition: smaller to left, larger to right
    left = [(d, v) for d, v in pairs if d < pivot_dist]
    equal = [(d, v) for d, v in pairs if d == pivot_dist]
    right = [(d, v) for d, v in pairs if d > pivot_dist]
    
    if k < len(left):
        return quickselect_kth(left, k)
    elif k < len(left) + len(equal):
        return equal[0]  # Any element in equal works (tie-breaking: point can be arbitrary)
    else:
        return quickselect_kth(right, k - len(left) - len(equal))


if __name__ == "__main__":
    # Test cases from problem
    print(knn_distance([3, 10, 52, 15], 19, 1))  # (4, 15)
    print(knn_distance([3, 10, 52, 15], 19, 2))  # (9, 10)
    print(knn_distance([3, 10, 52, 15], 19, 3))  # (16, 3)
