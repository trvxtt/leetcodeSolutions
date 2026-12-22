# Last updated: 12/22/2026, 12:59:35 PM
class Solution:
    def nthUglyNumber(self, n: int) -> int:
        
        heap = [1]

        for i in range(n):
            # print(heap)
            first = heap[0]
            heap.remove(first)
            for num in [2,3,5]:
                if first*num not in heap:
                    heap.append(first*num)
            heap.sort()

        return first