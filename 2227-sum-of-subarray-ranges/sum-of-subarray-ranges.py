class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        ans=0

        for left in range(n):
            minv,maxv=math.inf,-math.inf 
            for right in range(left,n):
                maxv=max(maxv,nums[right])
                minv=min(minv,nums[right])
                ans=ans+maxv-minv
        return ans     