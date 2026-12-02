class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        cur = 0
        res = k
        white = "W"

        for right, block in enumerate(blocks):
            # 1. in
            if blocks[right] is white:
                cur += 1
            
            left = right - k + 1
            if left < 0:
                continue
            
            # 2. update
            res = min(res, cur)
            if res == 0:
                break
            # 3. out
            if blocks[left] is white:
                cur -= 1
        
        return res

            
