# Last updated: 12/22/2026, 12:59:04 PM
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        frequency = {}

        for i in range(len(nums)):
            if nums[i] in frequency:
                frequency[nums[i]] += 1
            else:
                frequency[nums[i]] = 1

        sorted_freq = dict(sorted(frequency.items(), key = lambda x: x[1], reverse = True))

        print(list(sorted_freq))

        return list(sorted_freq.keys())[:k]
        