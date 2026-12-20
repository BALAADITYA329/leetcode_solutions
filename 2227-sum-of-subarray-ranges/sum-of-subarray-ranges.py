class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans=0
        for i in range(len(nums)):
            cur_min=cur_max=nums[i]
            for j in range(i+1,len(nums)):
                if nums[j]<cur_min:
                    cur_min=nums[j]
                elif nums[j]>cur_max:
                    cur_max=nums[j]
                ans+=cur_max-cur_min
        return ans