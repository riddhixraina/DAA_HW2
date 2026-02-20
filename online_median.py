"""
Problem 5: Online Median
Data structure to maintain a collection and return median in Θ(1) time.
Uses two heaps: max-heap for lower half, min-heap for upper half.
"""

import heapq


class OnlineMedian:
    """
    Maintains numbers and supports O(log n) insert and Θ(1) median.
    - lower: max-heap (implemented as min-heap of negatives) for lower half
    - upper: min-heap for upper half
    - Invariant: |size(lower) - size(upper)| <= 1
    - Median: max of lower (if more elements) or min of upper, or average of both
    """

    def __init__(self):
        self.lower = []  # Max-heap: store negatives for heapq (min-heap)
        self.upper = []  # Min-heap

    def insert(self, x):
        """Insert x. O(log n) time."""
        if not self.lower or x <= -self.lower[0]:
            heapq.heappush(self.lower, -x)
        else:
            heapq.heappush(self.upper, x)

        # Rebalance to maintain |lower| - |upper| <= 1
        if len(self.lower) > len(self.upper) + 1:
            heapq.heappush(self.upper, -heapq.heappop(self.lower))
        elif len(self.upper) > len(self.lower):
            heapq.heappush(self.lower, -heapq.heappop(self.upper))

    def median(self):
        """Return median. Θ(1) time. Returns NaN if empty."""
        if not self.lower and not self.upper:
            return float('nan')

        if len(self.lower) > len(self.upper):
            return -self.lower[0]
        elif len(self.upper) > len(self.lower):
            return self.upper[0]
        else:
            return (-self.lower[0] + self.upper[0]) / 2


