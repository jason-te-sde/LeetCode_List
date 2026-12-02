from collections import Counter
class Solution:
    def maxSum(self, nums: List[int], m: int, k: int) -> int:
        res = 0
        cur = 0
        cnt = Counter()

        for right, num in enumerate(nums):
            # 1. in
            cur += num
            cnt[num] += 1
            left = right - k + 1
            if left < 0:
                continue
            
            # 2. update
            if len(cnt) >= m:
                res = max(res, cur)
            
            # 3. out
            cur -= nums[left]
            cnt[nums[left]] -= 1
            if cnt[nums[left]] == 0:
                del cnt[nums[left]]
        
        return res


        