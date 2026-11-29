class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:
        nonzero=len(nums)-nums.count(0)
        swaps=0
        for i in range(nonzero):
            if nums[i]==0:
                swaps+=1
        return swaps