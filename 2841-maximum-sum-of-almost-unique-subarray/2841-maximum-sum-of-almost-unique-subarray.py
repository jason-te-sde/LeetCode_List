from collections import Counter
class Solution:
    def maxSum(self, nums: List[int], m: int, k: int) -> int:
        res = 0
        cur = 0
        cnt = Counter()

        for right, put in enumerate(nums):
            # 1. in
            cur += put
            cnt[put] += 1
            left = right - k + 1
            if left < 0:
                continue
            
            # 2. update
            if len(cnt) >= m:
                res = max(res, cur)
            
            # 3. out
            out = nums[left]
            cur -= out
            cnt[out] -= 1
            if cnt[out] == 0:
                del cnt[out]
        
        return res


        