class Solution:
    def getAverages(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        # init with a all -1 array, size n
        avgs = [-1] * n
        cur = 0
        window_length = 2 * k + 1

        # edge case: 
        if window_length > n:
            return avgs

        for right, num in enumerate(nums):
            # 1. in
            cur += num
            left = right - 2 * k
            middle = right - k
            if left < 0:
                continue

            # 2. update
            avgs[middle] = cur // window_length

            # 3. out
            cur -= nums[left]
        
        return avgs
