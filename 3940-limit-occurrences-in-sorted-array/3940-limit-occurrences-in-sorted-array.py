class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:
        ans=[]
        for x in nums:
            if len(ans) < k or ans[-k] != x:
                ans.append(x)
                
        return ans